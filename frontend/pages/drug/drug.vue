<template>
  <view class="app-shell top-safe secondary-page">
    <view class="secondary-hero glass-card">
      <view class="secondary-top">
        <text class="secondary-back" @click="goBack">返回</text>
        <text class="capsule">Medication Library</text>
      </view>
      <text class="secondary-title">药品查询</text>
      <text class="secondary-desc">以卡片方式展示常见药物和服用提示，后续可以再接更真实的药品数据源。</text>
    </view>

    <view class="page-panel solid-card">
      <view class="drug-list">
        <view class="drug-card" v-for="drug in drugList" :key="drug.id">
          <image :src="drug.avatar" mode="aspectFill" class="drug-avatar"></image>
          <view class="drug-main">
            <text class="drug-name">{{ drug.name }}</text>
            <text class="drug-usage">{{ drug.usage }}</text>
          </view>
        </view>
      </view>

      <view class="secondary-footer" v-if="loading">
        <text class="secondary-footer-text">正在加载更多药品...</text>
      </view>

      <button class="secondary-btn footer-btn" v-if="hasMore && !loading" @click="loadDrugData">加载更多</button>
      <view class="secondary-footer" v-if="!hasMore && !loading">
        <text class="secondary-footer-text">常见药品已展示完毕</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      drugList: [],
      page: 1,
      pageSize: 10,
      hasMore: true,
      loading: false
    }
  },
  onLoad() {
    this.loadDrugData()
  },
  methods: {
    goBack() {
      uni.navigateBack({
        delta: 1
      })
    },
    async loadDrugData() {
      if (!this.hasMore || this.loading) return
      this.loading = true

      try {
        await new Promise((resolve) => setTimeout(resolve, 600))
        this.drugList = this.drugList.concat(this.generateMockData())

        if (this.page >= 3) {
          this.hasMore = false
        }
        this.page += 1
      } catch (error) {
        console.error('加载药品数据失败:', error)
        uni.showToast({
          title: '加载失败，请重试',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    generateMockData() {
      const drugTypes = ['感冒药', '退热药', '止痛药', '消炎药', '胃药', '止咳药', '抗过敏药']
      const usages = [
        '口服，一次 1 片，一日 2 次。',
        '饭后服用，一次 1 粒，一日 3 次。',
        '外用，涂抹于患处，每日 2 到 3 次。',
        '温水冲服，一次 1 袋，一日 2 次。',
        '成人一次 1 片，儿童减量，建议遵医嘱使用。'
      ]
      const mockData = []

      for (let i = 0; i < this.pageSize; i += 1) {
        const typeIndex = Math.floor(Math.random() * drugTypes.length)
        const usageIndex = Math.floor(Math.random() * usages.length)
        mockData.push({
          id: (this.page - 1) * this.pageSize + i + 1,
          name: `复方${drugTypes[typeIndex]} ${i + 1}`,
          avatar: `/static/drug/${(i % 10) + 1}.png`,
          usage: usages[usageIndex]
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

.drug-list {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
}

.drug-card {
  display: flex;
  align-items: center;
  gap: 20rpx;
  padding: 16rpx;
  border-radius: 22rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.drug-avatar {
  width: 110rpx;
  min-width: 110rpx;
  height: 110rpx;
  border-radius: 20rpx;
}

.drug-name {
  display: block;
  font-size: 30rpx;
  line-height: 1.5;
  color: var(--text-primary);
}

.drug-usage {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-secondary);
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
