<template>
  <view class="app-shell top-safe sub-page">
    <view class="sub-hero glass-card">
      <text class="capsule">Preferences</text>
      <text class="sub-title">设置</text>
      <text class="sub-desc">把设置页做得更像一组清晰的偏好卡片，同时去掉会跳到空页面的入口。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="settings-list">
        <view class="settings-item" @click="goAccountSecurity">
          <view>
            <text class="settings-title">账号与安全</text>
            <text class="settings-desc">查看当前登录状态与安全能力规划</text>
          </view>
          <text class="settings-arrow">进入</text>
        </view>

        <view class="settings-item">
          <view>
            <text class="settings-title">消息通知</text>
            <text class="settings-desc">是否接收系统通知提醒</text>
          </view>
          <switch class="switch" :checked="notificationEnabled" @change="onNotificationChange"></switch>
        </view>

        <view class="settings-item" @click="clearCache">
          <view>
            <text class="settings-title">清除缓存</text>
            <text class="settings-desc">当前缓存大小 {{ cacheSize }}</text>
          </view>
          <text class="settings-arrow">清理</text>
        </view>

        <view class="settings-item" @click="goFontSetting">
          <view>
            <text class="settings-title">字体大小</text>
            <text class="settings-desc">后续可接阅读偏好设置</text>
          </view>
          <text class="settings-arrow">查看</text>
        </view>

        <view class="settings-item" @click="goAboutUs">
          <view>
            <text class="settings-title">关于我们</text>
            <text class="settings-desc">了解产品定位与版本说明</text>
          </view>
          <text class="settings-arrow">查看</text>
        </view>

        <view class="settings-item danger" @click="handleLogout" v-if="isLogin">
          <view>
            <text class="settings-title">退出登录</text>
            <text class="settings-desc">清除本地登录状态并返回登录页</text>
          </view>
          <text class="settings-arrow">退出</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      notificationEnabled: true,
      cacheSize: '0.2MB',
      isLogin: false
    }
  },
  onShow() {
    this.checkLoginStatus()
    this.calculateCacheSize()
    this.initNotificationSetting()
  },
  methods: {
    checkLoginStatus() {
      const token = uni.getStorageSync('token')
      this.isLogin = !!token
    },
    initNotificationSetting() {
      const setting = uni.getStorageSync('notificationSetting')
      this.notificationEnabled = setting?.enabled !== false
    },
    calculateCacheSize() {
      this.cacheSize = '0.2MB'
    },
    goAccountSecurity() {
      uni.showToast({
        title: '账号安全页待补充',
        icon: 'none'
      })
    },
    onNotificationChange(e) {
      this.notificationEnabled = e.detail.value
      uni.setStorageSync('notificationSetting', {
        enabled: this.notificationEnabled
      })
      uni.showToast({
        title: this.notificationEnabled ? '通知已开启' : '通知已关闭',
        icon: 'none'
      })
    },
    clearCache() {
      uni.showModal({
        title: '提示',
        content: '确定要清除缓存吗？',
        success: (res) => {
          if (res.confirm) {
            const token = uni.getStorageSync('token')
            const userInfo = uni.getStorageSync('userInfo')
            uni.clearStorageSync()
            if (token) {
              uni.setStorageSync('token', token)
            }
            if (userInfo) {
              uni.setStorageSync('userInfo', userInfo)
            }
            uni.setStorageSync('notificationSetting', {
              enabled: this.notificationEnabled
            })
            this.cacheSize = '0.0MB'
            uni.showToast({
              title: '缓存已清除',
              icon: 'success'
            })
          }
        }
      })
    },
    goFontSetting() {
      uni.showToast({
        title: '字体设置页待补充',
        icon: 'none'
      })
    },
    goAboutUs() {
      uni.showModal({
        title: '关于智慧健康助手',
        content: '这是一个基于 RAG 的医疗健康咨询 AI 助手，当前版本重点优化了前端体验与页面结构。',
        showCancel: false
      })
    },
    handleLogout() {
      if (!this.isLogin) return
      uni.showModal({
        title: '提示',
        content: '确定要退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            this.checkLoginStatus()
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
    }
  }
}
</script>

<style scoped>
.sub-page {
  padding-bottom: 120rpx;
}

.sub-hero {
  padding: 28rpx 24rpx;
  border-radius: 30rpx;
  margin-bottom: var(--page-gap);
}

.sub-title {
  display: block;
  margin-top: 20rpx;
  font-size: 38rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.sub-desc {
  display: block;
  margin-top: 16rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-secondary);
}

.settings-list {
  display: flex;
  flex-direction: column;
  gap: 16rpx;
}

.settings-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20rpx;
  padding: 20rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.settings-item.danger .settings-title,
.settings-item.danger .settings-arrow {
  color: #b05325;
}

.settings-title {
  display: block;
  font-size: 28rpx;
  color: var(--text-primary);
}

.settings-desc {
  display: block;
  margin-top: 10rpx;
  font-size: 23rpx;
  line-height: 1.6;
  color: var(--text-tertiary);
}

.settings-arrow {
  font-size: 24rpx;
  color: var(--brand-primary);
}

.switch {
  transform: scale(0.8);
}
</style>
