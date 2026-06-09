<template>
  <view class="app-shell top-safe sub-page">
    <view class="sub-hero glass-card">
      <text class="capsule">Consult Records</text>
      <text class="sub-title">我的问诊</text>
      <text class="sub-desc">把问诊状态和咨询记录整理得更像专业产品里的任务中心，而不是零散列表。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="tab-row">
        <view class="tab-chip" :class="{ active: activeTab === 0 }" @click="activeTab = 0">待处理</view>
        <view class="tab-chip" :class="{ active: activeTab === 1 }" @click="activeTab = 1">已完成</view>
        <view class="tab-chip" :class="{ active: activeTab === 2 }" @click="activeTab = 2">已取消</view>
      </view>

      <view v-if="activeTab === 0">
        <view class="record-card" v-for="item in pendingConsult" :key="item.id">
          <image :src="item.doctorAvatar" mode="aspectFill" class="record-avatar"></image>
          <view class="record-main">
            <text class="record-title">{{ item.doctorName }} · {{ item.doctorDept }}</text>
            <text class="record-meta">问诊时间 · {{ item.consultTime }}</text>
            <text class="record-status pending">待医生接诊</text>
          </view>
          <text class="record-link" @click="goConsultDetail(item.id)">详情</text>
        </view>
        <view class="empty-box" v-if="pendingConsult.length === 0">
          <text class="empty-title">暂无待处理问诊</text>
          <button class="primary-btn empty-btn" @click="goStartConsult">立即问诊</button>
        </view>
      </view>

      <view v-else-if="activeTab === 1">
        <view class="record-card" v-for="item in finishedConsult" :key="item.id">
          <image :src="item.doctorAvatar" mode="aspectFill" class="record-avatar"></image>
          <view class="record-main">
            <text class="record-title">{{ item.doctorName }} · {{ item.doctorDept }}</text>
            <text class="record-meta">问诊时间 · {{ item.consultTime }}</text>
            <text class="record-status success">已完成</text>
          </view>
          <text class="record-link" @click="goConsultDetail(item.id)">详情</text>
        </view>
      </view>

      <view v-else class="empty-box">
        <text class="empty-title">暂无已取消问诊</text>
        <text class="empty-desc">如果后续增加取消逻辑，这里会同步展示。</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      activeTab: 0,
      pendingConsult: [
        {
          id: 1001,
          doctorAvatar: '/static/ai/assistant-avatar.png',
          doctorName: '张医生',
          doctorDept: '内科',
          consultTime: '2026-06-09 14:30'
        }
      ],
      finishedConsult: [
        {
          id: 1002,
          doctorAvatar: '/static/ai/assistant-avatar.png',
          doctorName: '李医生',
          doctorDept: '儿科',
          consultTime: '2026-06-07 09:15'
        }
      ]
    }
  },
  methods: {
    goConsultDetail(consultId) {
      uni.showToast({
        title: `会话 ${consultId} 的详情能力待补充`,
        icon: 'none'
      })
    },
    goStartConsult() {
      uni.switchTab({
        url: '/pages/ai-consult/ai-consult'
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

.tab-row {
  display: flex;
  gap: 14rpx;
  margin-bottom: 22rpx;
}

.tab-chip {
  flex: 1;
  height: 72rpx;
  border-radius: 999rpx;
  background: #f1f6f4;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  color: var(--text-secondary);
}

.tab-chip.active {
  background: linear-gradient(135deg, #0f766e, #1e6e77);
  color: #ffffff;
}

.record-card {
  display: flex;
  align-items: center;
  gap: 18rpx;
  padding: 16rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
  margin-bottom: 16rpx;
}

.record-avatar {
  width: 92rpx;
  min-width: 92rpx;
  height: 92rpx;
  border-radius: 18rpx;
}

.record-main {
  flex: 1;
}

.record-title {
  display: block;
  font-size: 28rpx;
  color: var(--text-primary);
}

.record-meta {
  display: block;
  margin-top: 10rpx;
  font-size: 23rpx;
  color: var(--text-tertiary);
}

.record-status {
  display: block;
  margin-top: 12rpx;
  font-size: 24rpx;
}

.record-status.pending {
  color: #c26a2e;
}

.record-status.success {
  color: var(--brand-primary);
}

.record-link {
  font-size: 24rpx;
  color: var(--brand-primary);
}

.empty-box {
  padding: 50rpx 10rpx 10rpx;
  text-align: center;
}

.empty-title {
  display: block;
  font-size: 30rpx;
  color: var(--text-primary);
}

.empty-desc {
  display: block;
  margin-top: 12rpx;
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.empty-btn {
  width: 100%;
  margin-top: 26rpx;
}
</style>
