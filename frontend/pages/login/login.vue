<template>
  <view class="login-container">
    <view class="logo">
      <image src="/static/login1.jpg" ></image>
      <text class="title">医疗健康助手</text>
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
          placeholder="请输入密码" 
          v-model="password"
          :password="true"
        />
      </view>
      
      <button class="login-btn" @click="handleLogin">登录</button>
      
      <view class="link-group">
        <text class="forget-link" @click="goForget">忘记密码？</text>
        <text class="register-link" @click="goRegister">还没账号？立即注册</text>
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
    // 检查是否已登录
    const token = uni.getStorageSync('token')
    if (token) {
      uni.switchTab({
        url: '/pages/index/index'
      })
    }
  },
  methods: {
    async handleLogin() {
      // 前端简单验证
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
      
      try {
        // 显示加载中提示
        uni.showLoading({ title: '登录中...' })
        
        // 调用后端登录接口（就是你提到的这段代码）
        const res = await uni.request({
          url: 'http://127.0.0.1:8001/api/login',  // FastAPI服务地址
          method: 'POST',
          data: { phone: this.phone, password: this.password }
        })
        
        // 隐藏加载提示
        uni.hideLoading()
        
        // 处理接口返回结果
        if (res.data.code === 0) {
          // 登录成功，保存用户信息和token
          uni.setStorageSync('userInfo', res.data.data.userInfo)
          uni.setStorageSync('token', res.data.data.token)
          
          uni.showToast({
            title: '登录成功',
            icon: 'success'
          })
          
          // 跳转到首页
          setTimeout(() => {
            uni.switchTab({
              url: '/pages/index/index'
            })
          }, 1000)
        } else if (res.data.code === 1001) {
          // 手机号不存在，提示注册
          uni.showModal({
            title: '提示',
            content: '该手机号未注册，是否前往注册？',
            success: (modalRes) => {
              if (modalRes.confirm) {
                this.goRegister()
              }
            }
          })
        } else if (res.data.code === 1002) {
          // 密码错误
          uni.showToast({
            title: '密码错误，请重新输入',
            icon: 'none'
          })
        } else {
          // 其他错误
          uni.showToast({
            title: res.data.message || '登录失败',
            icon: 'none'
          })
        }
      } catch (error) {
        // 网络错误处理
        uni.hideLoading()
        uni.showToast({
          title: '网络错误，请检查连接',
          icon: 'none'
        })
        console.error('登录请求失败:', error)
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
/* 样式保持不变 */
.login-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #f5f7fa;
  padding: 80rpx 50rpx;
}

.logo {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 20rpx;
}

.logo image {
  width: 650rpx;
  height: 350rpx;
  margin-bottom: 30rpx;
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

.login-btn {
  width: 100%;
  height: 100rpx;
  line-height: 100rpx;
  background-color: #36D1DC;
  color: #fff;
  border-radius: 80rpx;
  font-size: 34rpx;
  margin-top: 50rpx;
}

.link-group {
  display: flex;
  justify-content: space-between;
  margin-top: 40rpx;
  padding: 0 20rpx;
}

.forget-link, .register-link {
  font-size: 28rpx;
  color: #666;
}

.register-link {
  color: #36D1DC;
}
</style>
