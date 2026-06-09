<template>
  <view class="app-shell top-safe sub-page">
    <view class="sub-hero glass-card">
      <text class="capsule">Health Metrics</text>
      <text class="sub-title">健康档案</text>
      <text class="sub-desc">这里展示个人健康总览和每日打卡，更像 Apple Health 的轻量化摘要页。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="metric-grid">
        <view class="metric-item">
          <text class="metric-label">今日步数</text>
          <text class="metric-value">{{ stepCount }}</text>
          <text class="metric-note">目标 10000 步</text>
        </view>
        <view class="metric-item">
          <text class="metric-label">睡眠时长</text>
          <text class="metric-value">{{ sleepDuration }}h</text>
          <text class="metric-note">建议 7-9 小时</text>
        </view>
        <view class="metric-item">
          <text class="metric-label">热量消耗</text>
          <text class="metric-value">{{ calorieBurned }}</text>
          <text class="metric-note">昨天 {{ yesterdayCalorie }}</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Tips</text>
          <view class="section-title">今日建议</view>
        </view>
      </view>
      <view class="tips-list">
        <view class="tip-card" v-for="(tip, index) in healthTips" :key="index">{{ tip }}</view>
      </view>
    </view>

    <view class="page-panel solid-card">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Check In</text>
          <view class="section-title">健康打卡</view>
        </view>
      </view>
      <view class="check-grid">
        <view
          class="check-item"
          :class="{ checked: item.checked }"
          v-for="(item, index) in checkinItems"
          :key="item.text"
          @click="handleCheckin(index)"
        >
          <text class="check-text">{{ item.text }}</text>
          <text class="check-mark">{{ item.checked ? '已完成' : '待完成' }}</text>
        </view>
      </view>
      <button class="secondary-btn empty-btn" @click="goHealthReport">查看健康报告</button>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      stepCount: 8500,
      sleepDuration: 6.5,
      calorieBurned: 1800,
      yesterdayCalorie: 1600,
      healthTips: [
        '晨起先补充一杯温水，帮助身体更平稳地进入白天状态。',
        '连续久坐超过一小时，建议起身活动 5 到 10 分钟。',
        '晚餐尽量减少高油高盐，给睡眠和消化都留出余量。'
      ],
      checkinItems: [
        { text: '饮水达标', checked: true },
        { text: '运动 30 分钟', checked: false },
        { text: '规律早餐', checked: true },
        { text: '23 点前休息', checked: false }
      ]
    }
  },
  methods: {
    handleCheckin(index) {
      this.checkinItems[index].checked = !this.checkinItems[index].checked
      uni.showToast({
        title: this.checkinItems[index].checked ? '打卡成功' : '已取消打卡',
        icon: 'none'
      })
    },
    goHealthReport() {
      uni.showToast({
        title: '健康报告页待补充',
        icon: 'none'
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

.metric-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14rpx;
}

.metric-item {
  padding: 20rpx 16rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.metric-label,
.metric-note {
  display: block;
  font-size: 22rpx;
  color: var(--text-tertiary);
}

.metric-value {
  display: block;
  margin-top: 12rpx;
  font-size: 30rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.metric-note {
  margin-top: 10rpx;
}

.tips-list,
.check-grid {
  display: flex;
  flex-direction: column;
  gap: 16rpx;
}

.metric-item:last-child {
  grid-column: span 2;
}

.tip-card,
.check-item {
  padding: 20rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
  font-size: 25rpx;
  line-height: 1.7;
  color: var(--text-secondary);
}

.check-item.checked {
  background: linear-gradient(135deg, #0f766e, #1e6e77);
}

.check-text {
  display: block;
  font-size: 28rpx;
  color: inherit;
}

.check-item.checked .check-text,
.check-item.checked .check-mark {
  color: #ffffff;
}

.check-mark {
  display: block;
  margin-top: 10rpx;
  font-size: 22rpx;
  color: var(--text-tertiary);
}

.empty-btn {
  width: 100%;
  margin-top: 24rpx;
}
</style>
