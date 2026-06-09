<template>
  <view class="register-container">
    <view class="logo">
      <text class="title">账号注册</text>
    </view>
    
    <view class="form">
      <view class="input-group">
        <text class="icon">📱</text>
        <input 
          type="number" 
          placeholder="请输入手机号" 
          v-model="phone"
          maxlength="11"
        />
      </view>
      
      <view class="input-group">
        <text class="icon">🔒</text>
        <input 
          type="password" 
          placeholder="请设置密码（至少6位）" 
          v-model="password"
          :password="true"
        />
      </view>
      
      <view class="input-group">
        <text class="icon">🔒</text>
        <input 
          type="password" 
          placeholder="请确认密码" 
          v-model="confirmPassword"
          :password="true"
        />
      </view>
      
      <button class="register-btn" @click="handleRegister">注册</button>
      
      <view class="login-link" @click="goLogin">
        已有账号？立即登录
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
      // 表单验证
      if (!this.phone || this.phone.length !== 11) {
        uni.showToast({
          title: '请输入正确的手机号',
          icon: 'none'
        })
        return
      }
      
      if (!this.password || this.password.length < 6) {
        uni.showToast({
          title: '请输入至少6位密码',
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
        uni.showLoading({ title: '注册中...' })
        
        // 调用后端注册接口
        const res = await uni.request({
          url: 'http://127.0.0.1:8001/api/register',  // FastAPI注册接口地址
          method: 'POST',
          data: { 
            phone: this.phone, 
            password: this.password,
            confirm_password: this.confirmPassword
          }
        })
        
        uni.hideLoading()
        
        if (res.data.code === 0) {
          // 注册成功
          uni.showToast({
            title: '注册成功，请登录',
            icon: 'success'
          })
          
          // 跳转到登录页
          setTimeout(() => {
            uni.navigateBack()
          }, 1000)
        } else if (res.data.code === 2001) {
          // 手机号已存在
          uni.showToast({
            title: '该手机号已注册，请直接登录',
            icon: 'none'
          })
        } else {
          // 其他错误
          uni.showToast({
            title: res.data.message || '注册失败',
            icon: 'none'
          })
        }
      } catch (error) {
        uni.hideLoading()
        uni.showToast({
          title: '网络错误，请稍后重试',
          icon: 'none'
        })
        console.error('注册失败:', error)
      }
    },
    goLogin() {
      uni.navigateBack()
    }
  }
}
</script>

<style scoped>
.register-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #f5f7fa;
  padding: 80rpx 50rpx;
}

.logo {
  display: flex;
  justify-content: center;
  margin-bottom: 60rpx;
}

.title {
  font-size: 40rpx;
  font-weight: bold;
  color: #333;
}

.form {
  flex: 1;
}

.input-group {
  display: flex;
  align-items: center;
  background-color: #fff;
  border-radius: 80rpx;
  padding: 0 30rpx;
  margin-bottom: 30rpx;
  height: 100rpx;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
}

.icon {
  font-size: 36rpx;
  color: #666;
  margin-right: 20rpx;
  width: 40rpx;
  text-align: center;
}

.input-group input {
  flex: 1;
  height: 100%;
  font-size: 32rpx;
}

.register-btn {
  width: 100%;
  height: 100rpx;
  line-height: 100rpx;
  background-color: #36D1DC;
  color: #fff;
  border-radius: 80rpx;
  font-size: 34rpx;
  margin-top: 50rpx;
}

.login-link {
  text-align: center;
  margin-top: 40rpx;
  font-size: 28rpx;
  color: #36D1DC;
}
</style>
