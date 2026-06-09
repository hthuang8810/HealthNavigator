<template>
  <view class="drug-container">
    <!-- 导航栏标题（带返回按钮） -->
    <view class="navbar">
      <view class="back-button" @click="goBack">
        <text class="back-icon">←</text>
      </view>
      <text class="nav-title">药品查询</text>
    </view>
    
    <!-- 药品列表 -->
    <view class="drug-list">
      <view class="drug-item" v-for="(drug, index) in drugList" :key="index">
        <!-- 药品头像 -->
        <image :src="drug.avatar" mode="widthFix" class="drug-avatar"></image>
        
        <!-- 药品信息 -->
        <view class="drug-info">
          <text class="drug-name">{{ drug.name }}</text>
          <text class="drug-usage">{{ drug.usage }}</text>
        </view>
      </view>
    </view>
    
    <!-- 加载提示/无更多提示 -->
    <view class="loading-footer" v-if="loading">
      <view class="loading-dots">
        <view class="dot"></view>
        <view class="dot"></view>
        <view class="dot"></view>
      </view>
      <text class="loading-text">加载中...</text>
    </view>
    
    <view class="no-more" v-if="!hasMore && !loading">
      <text>没有更多药品了</text>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      // 药品列表数据
      drugList: [],
      // 当前页码
      page: 1,
      // 每页加载数量
      pageSize: 10,
      // 是否还有更多数据
      hasMore: true,
      // 是否正在加载
      loading: false
    }
  },
  onLoad() {
    // 初始加载第一页数据
    this.loadDrugData();
    
    // 监听页面滚动，实现无限滚动
    this.bindScrollListener();
  },
  methods: {
    // 返回首页
    goBack() {
      uni.navigateBack({
        delta: 1  // 返回上一级页面，即首页
      })
    },
    
    // 绑定滚动监听
    bindScrollListener() {
      const that = this;
      
      // 监听页面滚动事件
      uni.onWindowScroll(function(res) {
        // 获取页面可滚动高度、当前滚动位置和窗口高度
        const { scrollTop, windowHeight, scrollHeight } = res;
        
        // 当滚动到距离底部200rpx以内，且不在加载中，且还有更多数据时，加载下一页
        if (scrollHeight - scrollTop - windowHeight < 200 && !that.loading && that.hasMore) {
          that.loadDrugData();
        }
      });
    },
    
    // 加载药品数据
    async loadDrugData() {
      if (!this.hasMore || this.loading) return;
      
      this.loading = true;
      
      try {
        // 模拟网络请求延迟
        await new Promise(resolve => setTimeout(resolve, 1000));
        
        // 模拟药品数据（实际项目中应从接口获取）
        const newDrugs = this.generateMockData();
        
        // 将新数据添加到列表
        this.drugList = [...this.drugList, ...newDrugs];
        
        // 控制最多加载3页数据（模拟数据有限）
        if (this.page >= 3) {
          this.hasMore = false;
        }
        
        this.page++;
      } catch (error) {
        console.error('加载药品数据失败:', error);
        uni.showToast({
          title: '加载失败，请重试',
          icon: 'none'
        });
      } finally {
        this.loading = false;
      }
    },
    
    // 生成模拟药品数据
    generateMockData() {
      // 药品类别和用途模拟数据
      const drugTypes = ['感冒药', '退烧药', '止痛药', '消炎药', '胃药', '止咳药', '抗过敏药'];
      const usages = [
        '口服，一次1片，一日3次',
        '饭后服用，一次2粒，一日2次',
        '外用，涂抹于患处，一日2-3次',
        '口服，一次1袋，一日3次，温水冲服',
        '成人一次2片，儿童减半，每日不超过4次'
      ];
      
      const mockData = [];
      
      for (let i = 0; i < this.pageSize; i++) {
        // 随机选择药品类型和用途
        const typeIndex = Math.floor(Math.random() * drugTypes.length);
        const usageIndex = Math.floor(Math.random() * usages.length);
        
        mockData.push({
          id: (this.page - 1) * this.pageSize + i + 1,
          name: `复方${drugTypes[typeIndex]}${i + 1}号`,
          avatar: `/static/drug/${(i % 5) + 1}.png`, // 假设有5张不同的药品图片
          usage: usages[usageIndex]
        });
      }
      
      return mockData;
    }
  },
  onUnload() {
    // 页面卸载时移除滚动监听
    uni.offWindowScroll();
  }
}
</script>

<style scoped>
.drug-container {
  min-height: 100vh;
  background-color: #f5f7fa;
  padding-top: 100rpx; /* 预留导航栏高度 */
}

/* 导航栏样式（带返回按钮） */
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 100rpx;
  background-color: #36D1DC;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
  padding: 0 30rpx;
}

.back-button {
  position: absolute;
  left: 30rpx;
  width: 60rpx;
  height: 60rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.back-icon {
  font-size: 36rpx;
  color: #fff;
  font-weight: bold;
}

.nav-title {
  font-size: 36rpx;
  color: #fff;
  font-weight: bold;
}

/* 药品列表样式 */
.drug-list {
  padding: 20rpx 30rpx;
}

.drug-item {
  display: flex;
  align-items: center;
  background-color: #fff;
  border-radius: 20rpx;
  padding: 25rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
}

.drug-avatar {
  width: 140rpx;
  height: 140rpx;
  border-radius: 10rpx;
  margin-right: 30rpx;
}

.drug-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.drug-name {
  font-size: 34rpx;
  color: #333;
  font-weight: bold;
  margin-bottom: 10rpx;
}

.drug-usage {
  font-size: 28rpx;
  color: #666;
  line-height: 40rpx;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* 加载提示样式 */
.loading-footer {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40rpx 0;
}

.loading-dots {
  display: flex;
  margin-bottom: 15rpx;
}

.dot {
  width: 15rpx;
  height: 15rpx;
  border-radius: 50%;
  background-color: #36D1DC;
  margin: 0 8rpx;
  animation: loading 1.4s infinite ease-in-out both;
}

.dot:nth-child(1) {
  animation-delay: -0.32s;
}

.dot:nth-child(2) {
  animation-delay: -0.16s;
}

@keyframes loading {
  0%, 80%, 100% {
    transform: scale(0);
  }
  40% {
    transform: scale(1);
  }
}

.loading-text {
  font-size: 28rpx;
  color: #999;
}

/* 无更多数据样式 */
.no-more {
  text-align: center;
  padding: 40rpx 0;
  font-size: 28rpx;
  color: #999;
}
</style>
