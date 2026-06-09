<template>
  <view class="mine-container">
    <!-- 用户信息 -->
    <view class="user-info">
      <view class="avatar-container" @click="chooseAvatar">
        <image 
          :src="userInfo.avatar || '/static/my/touxiang.webp'" 
          mode="widthFix" 
          class="avatar"
          @error="onImageError"
        ></image>
        <!-- 编辑图标，仅登录状态显示 -->
        <view class="edit-avatar-icon" v-if="isLogin">
          <text>✏️</text>
        </view>
      </view>
      <view class="user-details">
        <text class="username">{{ userInfo.username || '未登录' }}</text>
        <text class="user-id" v-if="userInfo.phone">账号：{{ userInfo.phone }}</text>
      </view>
      <button 
        class="login-btn" 
        @click="handleLoginOrEdit"
        v-if="!isLogin"
      >
        登录/注册
      </button>
    </view>
    
    <!-- 功能列表 -->
    <view class="function-list">
      <view class="function-item" @click="goMyConsult">
        <text class="icon">💬</text>
        <text class="text">我的问诊</text>
        <text class="arrow">→</text>
      </view>
      <view class="function-item" @click="goMyJobs">
        <text class="icon">💼</text>
        <text class="text">我的求职</text>
        <text class="arrow">→</text>
      </view>
      <view class="function-item" @click="goHealthRecord">
        <text class="icon">📊</text>
        <text class="text">健康档案</text>
        <text class="arrow">→</text>
      </view>
      <view class="function-item" @click="goSettings">
        <text class="icon">⚙️</text>
        <text class="text">设置</text>
        <text class="arrow">→</text>
      </view>
    </view>
    
    <!-- 退出登录按钮 -->
    <button 
      class="logout-btn" 
      @click="handleLogout"
      v-if="isLogin"
    >
      退出登录
    </button>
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
    // 获取用户信息
    this.getUserInfo()
  },
  methods: {
    getUserInfo() {
      const userInfo = uni.getStorageSync('userInfo')
      const token = uni.getStorageSync('token')
      
      this.userInfo = userInfo || {}
      this.isLogin = !!token
      
      // 验证token有效性并更新用户信息
      if (this.isLogin) {
        this.checkTokenAndUpdateUserInfo()
      }
    },
    
    // 验证token并更新用户信息
    checkTokenAndUpdateUserInfo() {
      const token = uni.getStorageSync('token')
      uni.request({
        url: 'http://localhost:8001/api/check-token',
        method: 'GET',
        data: { token },
        success: (res) => {
          if (res.data.code === 0) {
            // 更新本地存储的用户信息
            this.userInfo = res.data.data.userInfo
            uni.setStorageSync('userInfo', this.userInfo)
          } else {
            // token无效，清除登录状态
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            this.getUserInfo()
          }
        }
      })
    },
    
    handleLoginOrEdit() {
      if (this.isLogin) {
        // 已登录，跳转到编辑资料
        uni.showToast({
          title: '编辑资料功能开发中',
          icon: 'none'
        })
      } else {
        // 未登录，跳转到登录页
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
            uni.showLoading({ title: '处理中...' })
            // 清除本地存储
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            
            // 更新状态
            this.getUserInfo()
            
            uni.hideLoading()
            uni.showToast({
              title: '已退出登录',
              icon: 'none'
            })
            
            // 延迟跳转，确保提示框能显示
            setTimeout(() => {
              // 跳转到登录页
              uni.navigateTo({
                url: '/pages/login/login',
                animationType: 'slide-in-right',
                animationDuration: 300
              })
            }, 1000)
          }
        }
      })
    },
    
    // 图片加载失败处理
    onImageError() {
      this.userInfo.avatar = '/static/my/touxiang.webp'
    },
    
    // 选择并上传头像
    chooseAvatar() {
      if (!this.isLogin) {
        this.goLogin()
        return
      }
      
      // 选择图片
      uni.chooseImage({
        count: 1, // 只选一张图片
        sizeType: ['original', 'compressed'], // 可以指定原图还是压缩图
        sourceType: ['album', 'camera'], // 可以指定来源是相册还是相机
        success: (res) => {
          const tempFilePath = res.tempFilePaths[0]
          this.uploadAvatar(tempFilePath)
        }
      })
    },
    
    // 上传头像到服务器
    uploadAvatar(tempFilePath) {
      const token = uni.getStorageSync('token')
      
      // 构造带token参数的URL
      const url = `http://localhost:8001/api/upload-avatar?token=${encodeURIComponent(token)}`
      
      uni.showLoading({ title: '上传中...' })
      
      uni.uploadFile({
        url: url, // 带token参数的URL
        filePath: tempFilePath,
        name: 'file', // 与后端File参数名一致
        success: (uploadRes) => {
          uni.hideLoading()
          try {
            const data = JSON.parse(uploadRes.data)
            if (data.code === 0) {
              // 上传成功，更新头像显示和本地存储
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
          } catch (e) {
            console.error('解析上传结果失败', e)
            uni.showToast({
              title: '上传失败',
              icon: 'none'
            })
          }
        },
        fail: (err) => {
          uni.hideLoading()
          console.error('上传失败', err)
          uni.showToast({
            title: '上传失败',
            icon: 'none'
          })
        }
      })
    },
    
    // 检查登录状态，未登录则跳转登录页，返回true表示已登录
    checkLogin() {
      if (!this.isLogin) {
        this.goLogin()
        return false
      }
      return true
    },
    
    // 跳转我的问诊
    goMyConsult() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/my-consult/my-consult',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    
    // 跳转我的求职
    goMyJobs() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/my-jobs/my-jobs',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    
    // 跳转健康档案
    goHealthRecord() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/health-record/health-record',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    
    // 跳转设置
    goSettings() {
      if (!this.checkLogin()) return
      uni.navigateTo({
        url: '/pages/mine/settings/settings',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },
    
    // 跳转登录页
    goLogin() {
      uni.navigateTo({
        url: '/pages/mine/login/login',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    }
  }
}
</script>

<style scoped>
.mine-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

.user-info {
  background-color: #36D1DC;
  padding: 60rpx 30rpx;
  display: flex;
  align-items: center;
  color: white;
}

.avatar-container {
  position: relative;
}

.avatar {
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  border: 5rpx solid rgba(255, 255, 255, 0.3);
  margin-right: 30rpx;
}

.edit-avatar-icon {
  position: absolute;
  bottom: 0;
  right: 10rpx;
  width: 40rpx;
  height: 40rpx;
  background-color: rgba(0, 0, 0, 0.5);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
}

.user-details {
  flex: 1;
}

.username {
  font-size: 36rpx;
  font-weight: bold;
  display: block;
  margin-bottom: 10rpx;
}

.user-id {
  font-size: 28rpx;
  opacity: 0.9;
}

.login-btn {
  background-color: white;
  color: #36D1DC;
  border-radius: 40rpx;
  padding: 0 30rpx;
  height: 70rpx;
  line-height: 70rpx;
  font-size: 28rpx;
}

.function-list {
  margin-top: 30rpx;
  background-color: white;
}

.function-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1px solid #f1f1f1;
}

.icon {
  font-size: 36rpx;
  color: #36D1DC;
  margin-right: 30rpx;
  width: 40rpx;
  text-align: center;
}

.text {
  flex: 1;
  font-size: 32rpx;
  color: #333;
}

.arrow {
  font-size: 30rpx;
  color: #ccc;
}

.logout-btn {
  width: 90%;
  height: 100rpx;
  line-height: 100rpx;
  background-color: #fff;
  color: #FF5722;
  border: 1px solid #FF5722;
  font-size: 34rpx;
  border-radius: 50rpx;
  margin: 60rpx auto;
  display: block;
}
</style>