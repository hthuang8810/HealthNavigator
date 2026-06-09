<template>
  <view class="settings-container">
    <!-- 顶部标题栏 -->
    <view class="nav-bar">
      <text class="nav-title">设置</text>
    </view>

    <!-- 设置列表 -->
    <view class="settings-list">
      <!-- 账号与安全 -->
      <view class="setting-item" @click="goAccountSecurity">
        <text class="item-icon">🔒</text>
        <text class="item-text">账号与安全</text>
        <text class="arrow">→</text>
      </view>

      <!-- 消息通知 -->
      <view class="setting-item" @click="toggleNotification">
        <text class="item-icon">🔔</text>
        <text class="item-text">消息通知</text>
        <switch 
          class="switch" 
          :checked="notificationEnabled" 
          @change="onNotificationChange"
        ></switch>
      </view>

      <!-- 清除缓存 -->
      <view class="setting-item" @click="clearCache">
        <text class="item-icon">🧹</text>
        <text class="item-text">清除缓存</text>
        <text class="cache-size" v-if="cacheSize">（{{ cacheSize }}）</text>
      </view>

      <!-- 字体大小 -->
      <view class="setting-item" @click="goFontSetting">
        <text class="item-icon">📝</text>
        <text class="item-text">字体大小</text>
        <text class="arrow">→</text>
      </view>

      <!-- 关于我们 -->
      <view class="setting-item" @click="goAboutUs">
        <text class="item-icon">ℹ️</text>
        <text class="item-text">关于我们</text>
        <text class="arrow">→</text>
      </view>

      <!-- 退出登录（与mine页面逻辑复用） -->
      <view class="setting-item" @click="handleLogout">
        <text class="item-icon">🚪</text>
        <text class="item-text">退出登录</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      // 消息通知开关状态（可从本地存储读取）
      notificationEnabled: true,
      // 缓存大小（示例，实际需计算）
      cacheSize: '0.0MB',
      // 是否登录（复用mine页面逻辑）
      isLogin: false
    }
  },
  onShow() {
    // 初始化登录状态
    this.checkLoginStatus()
    // 初始化缓存大小
    this.calculateCacheSize()
    // 初始化消息通知状态
    this.initNotificationSetting()
  },
  methods: {
    // 检查登录状态（复用mine页面逻辑）
    checkLoginStatus() {
      const token = uni.getStorageSync('token')
      this.isLogin = !!token
    },

    // 初始化消息通知设置（从本地存储读取）
    initNotificationSetting() {
      const setting = uni.getStorageSync('notificationSetting')
      this.notificationEnabled = setting?.enabled !== false
    },

    // 计算缓存大小（示例逻辑，实际需遍历缓存文件）
    calculateCacheSize() {
      // 模拟缓存大小，实际可通过uni.getStorageInfoSync()或uni.getSavedFileList()计算
      this.cacheSize = '0.2MB' 
    },

    // 账号与安全
    goAccountSecurity() {
      uni.navigateTo({
        url: '/pages/mine/settings/account-security/account-security',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },

    // 消息通知开关切换
    onNotificationChange(e) {
      this.notificationEnabled = e.detail.value
      // 保存到本地存储
      uni.setStorageSync('notificationSetting', {
        enabled: this.notificationEnabled
      })
      uni.showToast({
        title: this.notificationEnabled ? '通知已开启' : '通知已关闭',
        icon: 'none'
      })
    },

    // 清除缓存
    clearCache() {
      uni.showModal({
        title: '提示',
        content: '确定要清除缓存吗？',
        success: (res) => {
          if (res.confirm) {
            // 清除本地缓存（示例：清除所有存储）
            uni.clearStorageSync()
            this.cacheSize = '0.0MB'
            uni.showToast({
              title: '缓存已清除',
              icon: 'success'
            })
          }
        }
      })
    },

    // 字体大小设置
    goFontSetting() {
      uni.navigateTo({
        url: '/pages/mine/settings/font-setting/font-setting',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },

    // 关于我们
    goAboutUs() {
      uni.navigateTo({
        url: '/pages/mine/settings/about-us/about-us',
        animationType: 'slide-in-right',
        animationDuration: 300
      })
    },

    // 退出登录（复用mine页面逻辑）
    handleLogout() {
      if (!this.isLogin) return
      uni.showModal({
        title: '提示',
        content: '确定要退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            uni.removeStorageSync('userInfo')
            uni.removeStorageSync('token')
            this.checkLoginStatus() // 更新登录状态
            uni.showToast({
              title: '已退出登录',
              icon: 'none'
            })
            // 跳转登录页
            setTimeout(() => {
              uni.navigateTo({
                url: '/pages/login/login',
                animationType: 'slide-in-right',
                animationDuration: 300
              })
            }, 1000)
          }
        }
      })
    }
  }
}
</script>

<style scoped>
.settings-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

/* 标题栏 */
.nav-bar {
  height: 120rpx;
  background-color: #36D1DC;
  display: flex;
  justify-content: center;
  align-items: center;
}
.nav-title {
  font-size: 36rpx;
  font-weight: 600;
  color: #fff;
}

/* 设置列表 */
.settings-list {
  margin-top: 20rpx;
  background-color: #fff;
}

/* 列表项 */
.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 30rpx;
  border-bottom: 1px solid #f1f1f1;
}
.item-icon {
  font-size: 36rpx;
  color: #36D1DC;
  margin-right: 20rpx;
  width: 40rpx;
  text-align: center;
}
.item-text {
  flex: 1;
  font-size: 32rpx;
  color: #333;
}

/* 开关 */
.switch {
  transform: scale(0.8);
}

/* 缓存大小 */
.cache-size {
  font-size: 26rpx;
  color: #999;
}

/* 箭头 */
.arrow {
  font-size: 30rpx;
  color: #ccc;
}
</style>