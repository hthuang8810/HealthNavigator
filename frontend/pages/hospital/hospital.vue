<template>
  <view class="app-shell top-safe secondary-page">
    <view class="secondary-hero glass-card">
      <view class="secondary-top">
        <text class="secondary-back" @click="goBack">返回</text>
        <text class="capsule">Nearby Care</text>
      </view>
      <text class="secondary-title">附近医院</text>
      <text class="secondary-desc">先用更安静的方式展示医疗机构列表，再决定后续是否接地图与定位能力。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="hospital-list">
        <view class="hospital-card" v-for="hospital in hospitalList" :key="hospital.id">
          <image :src="hospital.avatar" mode="aspectFill" class="hospital-avatar"></image>
          <view class="hospital-main">
            <text class="hospital-name">{{ hospital.name }}</text>
            <text class="hospital-distance">{{ hospital.distance }}</text>
          </view>
        </view>
      </view>

      <view class="secondary-footer" v-if="loading">
        <text class="secondary-footer-text">正在加载更多医院...</text>
      </view>

      <button class="secondary-btn footer-btn" v-if="hasMore && !loading" @click="loadHospitalData">加载更多</button>
      <view class="secondary-footer" v-if="!hasMore && !loading">
        <text class="secondary-footer-text">附近医院已全部展示完毕</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      hospitalList: [],
      page: 1,
      pageSize: 10,
      hasMore: true,
      loading: false
    }
  },
  onLoad() {
    this.loadHospitalData()
  },
  methods: {
    goBack() {
      uni.navigateBack({
        delta: 1
      })
    },
    async loadHospitalData() {
      if (!this.hasMore || this.loading) return
      this.loading = true

      try {
        await new Promise((resolve) => setTimeout(resolve, 600))
        this.hospitalList = this.hospitalList.concat(this.generateMockData())

        if (this.page >= 3) {
          this.hasMore = false
        }
        this.page += 1
      } catch (error) {
        console.error('加载医院数据失败:', error)
        uni.showToast({
          title: '加载失败，请重试',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    generateMockData() {
      const departments = ['综合医院', '专科医院', '中医医院', '妇幼保健院', '社区医院']
      const mockData = []

      for (let i = 0; i < this.pageSize; i += 1) {
        const distance = (Math.random() * 9 + 1).toFixed(1)
        const deptIndex = Math.floor(Math.random() * departments.length)
        mockData.push({
          id: (this.page - 1) * this.pageSize + i + 1,
          name: `市第${(this.page - 1) * this.pageSize + i + 1}${departments[deptIndex]}`,
          avatar: `/static/hospital/${(i % 10) + 1}.jpg`,
          distance: `${distance} 公里`
        })
      }

      return mockData
    }
  }
}
</script>

<style scoped>
.secondary-page {
  padding-bottom: 120rpx;
}

.secondary-hero {
  padding: 28rpx 24rpx;
  border-radius: 30rpx;
  margin-bottom: var(--page-gap);
}

.secondary-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.secondary-back {
  font-size: 24rpx;
  color: var(--text-secondary);
}

.secondary-title {
  display: block;
  margin-top: 24rpx;
  font-size: 38rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.secondary-desc {
  display: block;
  margin-top: 16rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-secondary);
}

.hospital-list {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.hospital-card {
  display: flex;
  align-items: center;
  gap: 20rpx;
  padding: 16rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.hospital-avatar {
  width: 110rpx;
  min-width: 110rpx;
  height: 110rpx;
  border-radius: 20rpx;
}

.hospital-name {
  display: block;
  font-size: 30rpx;
  line-height: 1.5;
  color: var(--text-primary);
}

.hospital-distance {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.secondary-footer {
  padding-top: 24rpx;
  text-align: center;
}

.secondary-footer-text {
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.footer-btn {
  width: 100%;
  margin-top: 24rpx;
}
</style>
