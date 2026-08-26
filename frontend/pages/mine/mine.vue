<template>
  <view class="app-shell top-safe mine-page">
    <view class="profile-card glass-card">
      <view class="profile-top">
        <view class="avatar-wrap" @click="chooseAvatar">
          <image
            :src="userInfo.avatar || '/static/ai/user-avatar.png'"
            mode="aspectFill"
            class="profile-avatar"
            @error="onImageError"
          ></image>
          <view class="avatar-edit" v-if="isLogin">编辑</view>
        </view>

        <view class="profile-copy">
          <text class="profile-eyebrow">Personal Health Hub</text>
          <text class="profile-name">{{ userInfo.username || '欢迎来到智慧健康助手' }}</text>
          <text class="profile-id">{{ userInfo.phone ? `账号 ${userInfo.phone}` : '登录后即可同步咨询、求职与健康记录' }}</text>
        </view>
      </view>

      <view class="profile-actions">
        <button class="primary-btn action-btn" v-if="!isLogin" @click="handleLoginOrEdit">登录 / 注册</button>
        <button class="secondary-btn action-btn" v-else @click="handleLoginOrEdit">编辑资料</button>
        <button class="secondary-btn action-btn" v-if="isLogin" @click="handleLogout">退出登录</button>
      </view>
    </view>

    <view class="page-panel solid-card summary-card">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Overview</text>
          <view class="section-title">我的总览</view>
        </view>
      </view>
      <view class="summary-grid">
        <view class="summary-item">
          <text class="summary-value">AI</text>
          <text class="summary-label">持续问诊入口</text>
        </view>
        <view class="summary-item">
          <text class="summary-value">Jobs</text>
          <text class="summary-label">医疗岗位管理</text>
        </view>
        <view class="summary-item">
          <text class="summary-value">Care</text>
          <text class="summary-label">健康记录整理</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card menu-card">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Workspace</text>
          <view class="section-title">功能中心</view>
        </view>
      </view>

      <view class="menu-list">
        <view class="menu-item" @click="goMyConsult">
          <view>
            <text class="menu-title">我的问诊</text>
            <text class="menu-desc">查看历史咨询与状态记录</text>
          </view>
          <text class="menu-arrow">进入</text>
        </view>
        <view class="menu-item" @click="goMyJobs">
          <view>
            <text class="menu-title">我的求职</text>
            <text class="menu-desc">管理投递和面试进展</text>
          </view>
          <text class="menu-arrow">进入</text>
        </view>
        <view class="menu-item" @click="goHealthRecord">
          <view>
            <text class="menu-title">健康档案</text>
            <text class="menu-desc">整理个人健康数据与打卡记录</text>
          </view>
          <text class="menu-arrow">进入</text>
        </view>
        <view class="menu-item" @click="goSettings">
          <view>
            <text class="menu-title">设置</text>
            <text class="menu-desc">通知、缓存和账户偏好</text>
          </view>
          <text class="menu-arrow">进入</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      userInfo: {},
      isLogin: false
    }
  },
  onShow() {
    this.getUserInfo()
  },
  methods: {
    getUserInfo() {
      const userInfo = uni.getStorageSync('userInfo')
      const token = uni.getStorageSync('token')
      this.userInfo = userInfo || {}
      this.isLogin = !!token

      if (this.isLogin) {
        this.checkTokenAndUpdateUserInfo()
      }
    },
    checkTokenAndUpdateUserInfo() {
      const token = uni.getStorageSync('token')
      uni.request({
        url: 'http://localhost:8001/api/check-token',
        method: 'GET',
        header: { 'Authorization': 'Bearer ' + token },
        success: (res) => {
          if (res.data.code === 0) {
            this.userInfo = res.data.data.userInfo
            uni.setStorageSync('userInfo', this.userInfo)
          } else {
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            this.getUserInfo()
          }
        }
      })
    },
    handleLoginOrEdit() {
      if (this.isLogin) {
        uni.showToast({
          title: '编辑资料功能开发中',
          icon: 'none'
        })
      } else {
        uni.navigateTo({
          url: '/pages/login/login',
          animationType: 'slide-in-right',
          animationDuration: 300
        })
      }
    },
    handleLogout() {
      uni.showModal({
        title: '提示',
        content: '确定要退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            this.getUserInfo()

            uni.showToast({
              title: '已退出登录',
              icon: 'none'
            })

            setTimeout(() => {
              uni.navigateTo({
                url: '/pages/login/login',
                animationType: 'slide-in-right',
                animationDuration: 300
              })
            }, 600)
          }
        }
      })
    },
    onImageError() {
      this.userInfo.avatar = '/static/ai/user-avatar.png'
    },
    chooseAvatar() {
      if (!this.isLogin) {
        this.goLogin()
        return
      }

      uni.chooseImage({
        count: 1,
        sizeType: ['original', 'compressed'],
        sourceType: ['album', 'camera'],
        success: (res) => {
          this.uploadAvatar(res.tempFilePaths[0])
        }
      })
    },
    uploadAvatar(tempFilePath) {
      const token = uni.getStorageSync('token')
      const url = 'http://localhost:8001/api/upload-avatar'

      uni.showLoading({
        title: '上传中...'
      })

      uni.uploadFile({
        url,
        filePath: tempFilePath,
        name: 'file',
        header: { 'Authorization': 'Bearer ' + token },
        success: (uploadRes) => {
          uni.hideLoading()
          try {
            const data = JSON.parse(uploadRes.data)
            if (data.code === 0) {
              this.userInfo.avatar = data.data.avatar_url
              uni.setStorageSync('userInfo', this.userInfo)
              uni.showToast({
                title: '头像上传成功',
                icon: 'success'
              })
            } else {
              uni.showToast({
                title: data.message || '上传失败',
                icon: 'none'
              })
            }
          } catch (error) {
            console.error('解析上传结果失败', error)
            uni.showToast({
              title: '上传失败',
              icon: 'none'
            })
          }
        },
        fail: (error) => {
          uni.hideLoading()
          console.error('上传失败', error)
          uni.showToast({
            title: '上传失败',
            icon: 'none'
          })
        }
      })
    },
    checkLogin() {
      if (!this.isLogin) {
        this.goLogin()
        return false
      }
      return true
    },
    goMyConsult() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/my-consult/my-consult',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    goMyJobs() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/my-jobs/my-jobs',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    goHealthRecord() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/health-record/health-record',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    goSettings() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/settings/settings',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    goLogin() {
      uni.navigateTo({
        url: '/pages/login/login',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    }
  }
}
</script>

<style scoped>
.mine-page {
  padding-bottom: 160rpx;
}

.profile-card {
  padding: 30rpx 26rpx;
  border-radius: 32rpx;
  margin-bottom: var(--page-gap);
}

.profile-top {
  display: flex;
  gap: 24rpx;
  align-items: center;
}

.avatar-wrap {
  position: relative;
}

.profile-avatar {
  width: 136rpx;
  height: 136rpx;
  border-radius: 30rpx;
  box-shadow: 0 20rpx 36rpx rgba(16, 35, 29, 0.16);
}

.avatar-edit {
  position: absolute;
  right: -4rpx;
  bottom: -4rpx;
  padding: 10rpx 16rpx;
  border-radius: 999rpx;
  background: rgba(15, 118, 110, 0.92);
  color: #ffffff;
  font-size: 20rpx;
}

.profile-copy {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.profile-eyebrow {
  font-size: 22rpx;
  letter-spacing: 3rpx;
  color: var(--brand-primary);
}

.profile-name {
  display: block;
  margin-top: 14rpx;
  font-size: 36rpx;
  line-height: 1.25;
  font-weight: 650;
  color: var(--text-primary);
}

.profile-id {
  display: block;
  margin-top: 14rpx;
  font-size: 23rpx;
  line-height: 1.7;
  color: var(--text-secondary);
}

.profile-actions {
  display: flex;
  gap: 16rpx;
  flex-wrap: wrap;
  margin-top: 28rpx;
}

.action-btn {
  min-width: 200rpx;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14rpx;
}

.summary-item {
  padding: 22rpx 18rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #fbfffe, #f4f8f7);
  border: 1px solid rgba(15, 118, 110, 0.08);
}

.summary-value {
  display: block;
  font-size: 30rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.summary-label {
  display: block;
  margin-top: 10rpx;
  font-size: 22rpx;
  line-height: 1.6;
  color: var(--text-tertiary);
}

.menu-list {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.summary-item:last-child {
  grid-column: span 2;
}

.menu-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20rpx;
  padding: 22rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.menu-title {
  display: block;
  font-size: 28rpx;
  font-weight: 600;
  color: var(--text-primary);
}

.menu-desc {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.menu-arrow {
  font-size: 22rpx;
  color: var(--brand-primary);
}
</style>
