<template>
  <view class="app-shell top-safe sub-page">
    <view class="sub-hero glass-card">
      <text class="capsule">Job Pipeline</text>
      <text class="sub-title">我的求职</text>
      <text class="sub-desc">投递记录、面试安排和状态变化统一收口到这里，避免再跳转到不存在的详情页。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="tab-row">
        <view class="tab-chip" :class="{ active: activeTab === 0 }" @click="activeTab = 0">待面试</view>
        <view class="tab-chip" :class="{ active: activeTab === 1 }" @click="activeTab = 1">已录用</view>
        <view class="tab-chip" :class="{ active: activeTab === 2 }" @click="activeTab = 2">已拒绝</view>
      </view>

      <view v-if="activeTab === 0">
        <view class="record-card" v-for="item in pendingJobs" :key="item.id">
          <image :src="item.companyLogo" mode="aspectFill" class="record-avatar"></image>
          <view class="record-main">
            <text class="record-title">{{ item.jobName }}</text>
            <text class="record-meta">{{ item.companyName }} · {{ item.city }}</text>
            <text class="record-status pending">面试时间 · {{ item.interviewTime }}</text>
          </view>
          <text class="record-link" @click="goJobDetail(item.id)">详情</text>
        </view>
      </view>

      <view v-else-if="activeTab === 1" class="empty-box">
        <text class="empty-title">暂无已录用岗位</text>
      </view>

      <view v-else class="empty-box">
        <text class="empty-title">暂无已拒绝岗位</text>
      </view>

      <button class="primary-btn empty-btn" @click="goSearchJob">去浏览岗位</button>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      activeTab: 0,
      pendingJobs: [
        {
          id: 2001,
          companyLogo: '/static/qiuzhi/qzneike.webp',
          companyName: '智慧医疗科技有限公司',
          jobName: '前端开发工程师',
          city: '北京',
          interviewTime: '06-12 14:00'
        },
        {
          id: 2002,
          companyLogo: '/static/qiuzhi/qzerke.webp',
          companyName: '省立儿童医院',
          jobName: 'uni-app 开发工程师',
          city: '上海',
          interviewTime: '06-15 10:30'
        }
      ]
    }
  },
  methods: {
    goJobDetail(jobId) {
      uni.showToast({
        title: `岗位 ${jobId} 的详情能力待补充`,
        icon: 'none'
      })
    },
    goSearchJob() {
      uni.switchTab({
        url: '/pages/job/job'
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

.record-link {
  font-size: 24rpx;
  color: var(--brand-primary);
}

.empty-box {
  padding: 40rpx 10rpx 10rpx;
  text-align: center;
}

.empty-title {
  display: block;
  font-size: 30rpx;
  color: var(--text-primary);
}

.empty-btn {
  width: 100%;
  margin-top: 26rpx;
}
</style>
