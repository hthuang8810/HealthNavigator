<template>
  <view class="auth-page">
    <view class="app-shell top-safe auth-shell">
      <view class="auth-hero">
        <text class="capsule">Create Account</text>
        <text class="auth-title">把注册体验做得更轻，让用户在第一次进入时就感受到产品的品质。</text>
        <text class="auth-desc">创建账户后，你就可以保存问诊记录、医疗求职状态和个人健康档案。</text>
      </view>

      <view class="auth-card solid-card">
        <text class="auth-card-title">创建你的账户</text>
        <text class="auth-card-subtitle">使用手机号完成注册</text>

        <view class="field">
          <text class="field-label">手机号</text>
          <input class="field-input" type="number" placeholder="请输入 11 位手机号" v-model="phone" maxlength="11" />
        </view>

        <view class="field">
          <text class="field-label">密码</text>
          <input class="field-input" type="password" placeholder="请设置至少 6 位密码" v-model="password" :password="true" />
        </view>

        <view class="field">
          <text class="field-label">确认密码</text>
          <input class="field-input" type="password" placeholder="请再次输入密码" v-model="confirmPassword" :password="true" />
        </view>

        <button class="primary-btn auth-btn" @click="handleRegister">注册</button>
        <text class="register-back" @click="goLogin">已有账号，返回登录</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      phone: '',
      password: '',
      confirmPassword: ''
    }
  },
  methods: {
    async handleRegister() {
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

      if (this.password !== this.confirmPassword) {
        uni.showToast({
          title: '两次输入的密码不一致',
          icon: 'none'
        })
        return
      }

      try {
        uni.showLoading({
          title: '注册中...'
        })

        const res = await uni.request({
          url: 'http://127.0.0.1:8001/api/register',
          method: 'POST',
          data: {
            phone: this.phone,
            password: this.password,
            confirm_password: this.confirmPassword
          }
        })

        uni.hideLoading()

        if (res.data.code === 0) {
          uni.showToast({
            title: '注册成功，请登录',
            icon: 'success'
          })

          setTimeout(() => {
            uni.navigateBack()
          }, 800)
        } else if (res.data.code === 2001) {
          uni.showToast({
            title: '该手机号已注册，请直接登录',
            icon: 'none'
          })
        } else {
          uni.showToast({
            title: res.data.message || '注册失败',
            icon: 'none'
          })
        }
      } catch (error) {
        uni.hideLoading()
        console.error('注册失败:', error)
        uni.showToast({
          title: '网络错误，请稍后再试',
          icon: 'none'
        })
      }
    },
    goLogin() {
      uni.navigateBack()
    }
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  background:
    radial-gradient(circle at top right, rgba(99, 199, 188, 0.18), rgba(99, 199, 188, 0) 28%),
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
  padding: 20rpx 6rpx 36rpx;
}

.auth-title {
  display: block;
  margin-top: 24rpx;
  font-size: 42rpx;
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
  margin-top: 22rpx;
}

.field-label {
  display: block;
  margin-bottom: 12rpx;
  font-size: 24rpx;
  color: var(--text-secondary);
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

.register-back {
  display: block;
  margin-top: 24rpx;
  text-align: center;
  font-size: 24rpx;
  color: var(--brand-primary);
}
</style>
