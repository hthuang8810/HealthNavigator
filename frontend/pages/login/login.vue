<template>
  <view class="auth-page">
    <view class="app-shell top-safe auth-shell">
      <view class="auth-hero">
        <text class="capsule">HealthNavigator</text>
        <text class="auth-title">让医疗咨询入口更安静、更可信，也更接近原生产品的体验。</text>
        <text class="auth-desc">
          登录后即可进入 AI 问诊、医疗求职和个人健康中心，继续此前的会话与记录。
        </text>
      </view>

      <view class="auth-card solid-card">
        <text class="auth-card-title">欢迎回来</text>
        <text class="auth-card-subtitle">使用手机号登录你的健康助手账户</text>

        <view class="field">
          <text class="field-label">手机号</text>
          <input
            class="field-input"
            type="number"
            placeholder="请输入 11 位手机号"
            v-model="phone"
            maxlength="11"
          />
        </view>

        <view class="field">
          <text class="field-label">密码</text>
          <input
            class="field-input"
            type="password"
            placeholder="请输入登录密码"
            v-model="password"
            :password="true"
          />
        </view>

        <button class="primary-btn auth-btn" @click="handleLogin">登录</button>

        <view class="auth-links">
          <text class="link" @click="goForget">忘记密码</text>
          <text class="link strong" @click="goRegister">创建账户</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      phone: '',
      password: ''
    }
  },
  onLoad() {
    const token = uni.getStorageSync('token')
    if (token) {
      uni.switchTab({
        url: '/pages/index/index'
      })
    }
  },
  methods: {
    async handleLogin() {
      if (!this.phone || this.phone.length !== 11) {
        uni.showToast({
          title: '请输入正确的手机号',
          icon: 'none'
        })
        return
      }

      if (!this.password || this.password.length < 6) {
        uni.showToast({
          title: '请输入至少 6 位密码',
          icon: 'none'
        })
        return
      }

      try {
        uni.showLoading({
          title: '登录中...'
        })

        const res = await uni.request({
          url: 'http://127.0.0.1:8001/api/login',
          method: 'POST',
          data: {
            phone: this.phone,
            password: this.password
          }
        })

        uni.hideLoading()

        if (res.data.code === 0) {
          uni.setStorageSync('userInfo', res.data.data.userInfo)
          uni.setStorageSync('token', res.data.data.token)

          uni.showToast({
            title: '登录成功',
            icon: 'success'
          })

          setTimeout(() => {
            uni.switchTab({
              url: '/pages/index/index'
            })
          }, 800)
        } else if (res.data.code === 1001) {
          uni.showModal({
            title: '提示',
            content: '该手机号尚未注册，是否前往注册？',
            success: (modalRes) => {
              if (modalRes.confirm) {
                this.goRegister()
              }
            }
          })
        } else if (res.data.code === 1002) {
          uni.showToast({
            title: '密码错误，请重新输入',
            icon: 'none'
          })
        } else {
          uni.showToast({
            title: res.data.message || '登录失败',
            icon: 'none'
          })
        }
      } catch (error) {
        uni.hideLoading()
        console.error('登录请求失败:', error)
        uni.showToast({
          title: '网络错误，请检查连接',
          icon: 'none'
        })
      }
    },
    goRegister() {
      uni.navigateTo({
        url: '/pages/register/register'
      })
    },
    goForget() {
      uni.showToast({
        title: '密码找回功能开发中',
        icon: 'none'
      })
    }
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  background:
    radial-gradient(circle at top left, rgba(99, 199, 188, 0.18), rgba(99, 199, 188, 0) 28%),
    linear-gradient(180deg, #f8fbfa 0%, #eef4f2 100%);
}

.auth-shell {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding-bottom: 50rpx;
}

.auth-hero {
  padding: 20rpx 6rpx 40rpx;
}

.auth-title {
  display: block;
  margin-top: 24rpx;
  font-size: 44rpx;
  line-height: 1.24;
  font-weight: 650;
  color: var(--text-primary);
}

.auth-desc {
  display: block;
  margin-top: 18rpx;
  font-size: 25rpx;
  line-height: 1.65;
  color: var(--text-secondary);
}

.auth-card {
  padding: 28rpx 24rpx;
  border-radius: 32rpx;
}

.auth-card-title {
  display: block;
  font-size: 34rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.auth-card-subtitle {
  display: block;
  margin-top: 12rpx;
  font-size: 24rpx;
  line-height: 1.6;
  color: var(--text-tertiary);
}

.field {
  margin-top: 24rpx;
}

.field-label {
  display: block;
  font-size: 24rpx;
  color: var(--text-secondary);
  margin-bottom: 12rpx;
}

.field-input {
  width: 100%;
  height: 84rpx;
  border-radius: 22rpx;
  background: #f6faf9;
  padding: 0 28rpx;
  font-size: 28rpx;
}

.auth-btn {
  width: 100%;
  margin-top: 34rpx;
}

.auth-links {
  display: flex;
  justify-content: space-between;
  margin-top: 26rpx;
}

.link {
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.link.strong {
  color: var(--brand-primary);
}
</style>
