<template>
  <view class="health-container">
    <!-- 顶部标题栏 -->
    <view class="nav-bar">
      <text class="nav-title">健康管理</text>
    </view>

    <!-- 健康数据概览卡片 -->
    <view class="health-data-card">
      <view class="data-item">
        <text class="data-title">今日步数</text>
        <text class="data-value">{{ stepCount }} 步</text>
        <text class="data-tip">目标：10000 步</text>
      </view>
      <view class="data-item">
        <text class="data-title">睡眠时长</text>
        <text class="data-value">{{ sleepDuration }} 小时</text>
        <text class="data-tip">建议：7 - 9 小时</text>
      </view>
      <view class="data-item">
        <text class="data-title">卡路里消耗</text>
        <text class="data-value">{{ calorieBurned }} 大卡</text>
        <text class="data-tip">昨日：{{ yesterdayCalorie }} 大卡</text>
      </view>
    </view>

    <!-- 健康建议区域 -->
    <view class="health-tips">
      <view class="tips-header">
        <text class="tips-title">今日健康建议</text>
      </view>
      <view class="tips-content">
        <text v-for="(tip, index) in healthTips" :key="index" class="tip-item">{{ tip }}</text>
      </view>
    </view>

    <!-- 健康打卡区域 -->
    <view class="checkin-section">
      <view class="checkin-header">
        <text class="checkin-title">健康打卡</text>
        <text class="checkin-subtitle">记录每日健康行为</text>
      </view>
      <view class="checkin-list">
        <view 
          class="checkin-item" 
          :class="{ checked: checkinItems[index].checked }" 
          v-for="(item, index) in checkinItems" 
          :key="index"
          @click="handleCheckin(index)"
        >
          <text class="item-text">{{ item.text }}</text>
          <text class="check-icon" v-if="item.checked">✔️</text>
        </view>
      </view>
    </view>

    <!-- 健康报告按钮 -->
    <button class="report-btn" @click="goHealthReport">查看健康报告</button>
  </view>
</template>

<script>
export default {
  data() {
    return {
      // 健康数据（可从接口获取或模拟）
      stepCount: 8500,
      sleepDuration: 6.5,
      calorieBurned: 1800,
      yesterdayCalorie: 1600,
      // 健康建议
      healthTips: [
        "晨起喝一杯温水，促进新陈代谢",
        "久坐1小时后起身活动5分钟",
        "晚餐避免高油高盐，以清淡为主"
      ],
      // 打卡项
      checkinItems: [
        { text: "喝水达标", checked: true },
        { text: "运动30分钟", checked: false },
        { text: "吃早餐", checked: true },
        { text: "早睡（23点前）", checked: false }
      ]
    };
  },
  methods: {
    // 处理打卡
    handleCheckin(index) {
      this.checkinItems[index].checked = !this.checkinItems[index].checked;
      // 可在此处调用接口，记录打卡状态到服务器
      uni.showToast({
        title: this.checkinItems[index].checked ? "打卡成功" : "取消打卡",
        icon: "none"
      });
    },
    // 跳转健康报告页面（假设已有对应的报告页面）
    goHealthReport() {
      uni.navigateTo({
        url: "/pages/mine/health-report/health-report",
        animationType: "slide-in-right",
        animationDuration: 300
      });
    }
  }
};
</script>

<style scoped>
.health-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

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

.health-data-card {
  background-color: #fff;
  margin: 30rpx;
  border-radius: 20rpx;
  padding: 30rpx;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-around;
  box-shadow: 0 4rpx 15rpx rgba(0, 0, 0, 0.05);
}
.data-item {
  width: 30%;
  text-align: center;
  margin-bottom: 30rpx;
}
.data-title {
  font-size: 28rpx;
  color: #999;
  display: block;
  margin-bottom: 10rpx;
}
.data-value {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  display: block;
  margin-bottom: 5rpx;
}
.data-tip {
  font-size: 24rpx;
  color: #666;
}

.health-tips {
  background-color: #fff;
  margin: 0 30rpx 30rpx;
  border-radius: 20rpx;
  padding: 30rpx;
  box-shadow: 0 4rpx 15rpx rgba(0, 0, 0, 0.05);
}
.tips-header {
  margin-bottom: 20rpx;
}
.tips-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
}
.tips-content {
  display: flex;
  flex-direction: column;
  gap: 15rpx;
}
.tip-item {
  font-size: 28rpx;
  color: #666;
  line-height: 1.5;
}

.checkin-section {
  background-color: #fff;
  margin: 0 30rpx 30rpx;
  border-radius: 20rpx;
  padding: 30rpx;
  box-shadow: 0 4rpx 15rpx rgba(0, 0, 0, 0.05);
}
.checkin-header {
  margin-bottom: 20rpx;
}
.checkin-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  display: block;
  margin-bottom: 5rpx;
}
.checkin-subtitle {
  font-size: 24rpx;
  color: #999;
}
.checkin-list {
  display: flex;
  flex-wrap: wrap;
  gap: 20rpx;
}
.checkin-item {
  flex: 1;
  background-color: #f5f7fa;
  border-radius: 10rpx;
  padding: 20rpx;
  text-align: center;
  font-size: 28rpx;
  color: #333;
  border: 1px solid transparent;
}
.checkin-item.checked {
  background-color: #36D1DC;
  color: #fff;
}
.check-icon {
  margin-left: 10rpx;
}

.report-btn {
  width: 80%;
  background-color: #36D1DC;
  color: #fff;
  border-radius: 50rpx;
  height: 88rpx;
  line-height: 88rpx;
  font-size: 30rpx;
  border: none;
  margin: 0 auto 60rpx;
  display: block;
}
</style>