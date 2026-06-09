<template>
  <view class="jobs-container">
    <!-- 顶部标题栏 -->
    <view class="nav-bar">
      <text class="nav-title">我的求职</text>
      <!-- 搜索职位按钮 -->
      <button class="search-btn" @click="goSearchJob">
        <text class="search-icon">🔍</text>
        <text class="search-text">搜索职位</text>
      </button>
    </view>

    <!-- 求职状态筛选栏 -->
    <view class="filter-tabs">
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 0 }"
        @click="activeTab = 0"
      >
        待面试
      </view>
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 1 }"
        @click="activeTab = 1"
      >
        已录用
      </view>
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 2 }"
        @click="activeTab = 2"
      >
        已拒绝
      </view>
    </view>

    <!-- 求职列表（按状态切换） -->
    <view class="jobs-list">
      <!-- 待面试列表 -->
      <view v-if="activeTab === 0">
        <view class="job-item" v-for="(item, index) in pendingJobs" :key="index">
          <!-- 公司信息 -->
          <view class="company-info">
            <image :src="item.companyLogo" class="company-logo" mode="widthFix"></image>
            <view class="company-detail">
              <text class="company-name">{{ item.companyName }}</text>
              <text class="company-industry">{{ item.industry }} · {{ item.scale }}</text>
            </view>
          </view>

          <!-- 职位信息 -->
          <view class="job-info">
            <text class="job-name">{{ item.jobName }}</text>
            <view class="job-tags">
              <text class="tag salary">{{ item.salary }}</text>
              <text class="tag city">{{ item.city }}</text>
              <text class="tag experience">{{ item.experience }}</text>
            </view>
          </view>

          <!-- 投递状态与操作 -->
          <view class="job-actions">
            <text class="pending-tag">待面试 {{ item.interviewTime }}</text>
            <view class="action-btns">
              <button class="detail-btn" @click="goJobDetail(item.id)">详情</button>
              <button class="cancel-btn" @click="cancelDelivery(item.id)">取消投递</button>
            </view>
          </view>
        </view>

        <!-- 空状态 -->
        <view class="empty-state" v-if="pendingJobs.length === 0">
          <image src="/static/my/empty-job.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无待面试的职位</text>
          <button class="go-search-btn" @click="goSearchJob">去搜索职位</button>
        </view>
      </view>

      <!-- 已录用列表 -->
      <view v-else-if="activeTab === 1">
        <view class="empty-state">
          <image src="/static/my/empty-job.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无已录用的职位</text>
        </view>
      </view>

      <!-- 已拒绝列表 -->
      <view v-else-if="activeTab === 2">
        <view class="empty-state">
          <image src="/static/my/empty-job.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无已拒绝的职位</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      activeTab: 0, // 0=待面试，1=已录用，2=已拒绝
      // 模拟待面试职位数据（实际项目从接口获取）
      pendingJobs: [
        {
          id: 2001,
          companyLogo: "/static/my/company1.webp", // 需确保项目有此图片
          companyName: "智联科技有限公司",
          industry: "互联网",
          scale: "100-500人",
          jobName: "前端开发工程师",
          salary: "18k-25k/月",
          city: "北京",
          experience: "3-5年",
          interviewTime: "10-12 14:00",
        },
        {
          id: 2002,
          companyLogo: "/static/my/company2.webp",
          companyName: "字节跳动",
          industry: "互联网",
          scale: "10000人以上",
          jobName: "uni-app开发工程师",
          salary: "20k-30k/月",
          city: "上海",
          experience: "1-3年",
          interviewTime: "10-15 10:30",
        }
      ]
    };
  },
  methods: {
    // 跳转到职位详情页（可后续新增详情页）
    goJobDetail(jobId) {
      uni.showToast({
        title: `查看职位ID:${jobId}的详情`,
        icon: "none",
        duration: 1500
      });
      // 实际项目跳转：
      // uni.navigateTo({ url: `/pages/job-detail/job-detail?id=${jobId}` });
    },

    // 取消投递
    cancelDelivery(jobId) {
      uni.showModal({
        title: "提示",
        content: "确定要取消该职位的投递吗？",
        success: (res) => {
          if (res.confirm) {
            // 模拟删除投递记录
            this.pendingJobs = this.pendingJobs.filter(item => item.id !== jobId);
            uni.showToast({ title: "已取消投递" });
          }
        }
      });
    },

    // 跳转到职位搜索页（可后续新增搜索页）
    goSearchJob() {
      uni.navigateTo({
        url: "/pages/job-search/job-search",
        animationType: "slide-in-right",
        animationDuration: 300
      });
    }
  }
};
</script>

<style scoped>
/* 容器基础样式 */
.jobs-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

/* 标题栏 */
.nav-bar {
  height: 100rpx;
  padding: 0 30rpx;
  background-color: #fff;
  border-bottom: 1px solid #f1f1f1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-sizing: border-box;
}
.nav-title {
  font-size: 34rpx;
  font-weight: 600;
  color: #333;
}
.search-btn {
  display: flex;
  align-items: center;
  background-color: #f5f7fa;
  color: #666;
  border-radius: 30rpx;
  padding: 0 20rpx;
  height: 60rpx;
  line-height: 60rpx;
  font-size: 26rpx;
}
.search-icon {
  margin-right: 8rpx;
}

/* 筛选标签 */
.filter-tabs {
  display: flex;
  background-color: #fff;
  height: 80rpx;
  line-height: 80rpx;
  border-bottom: 1px solid #f1f1f1;
}
.filter-tab {
  flex: 1;
  text-align: center;
  font-size: 30rpx;
  color: #666;
  position: relative;
}
.filter-tab.active {
  color: #36D1DC; /* 与“我的”页面主色调统一 */
}
.filter-tab.active::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 25%;
  width: 50%;
  height: 4rpx;
  background-color: #36D1DC;
}

/* 求职列表 */
.jobs-list {
  padding: 20rpx;
  box-sizing: border-box;
}
.job-item {
  background-color: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
}

/* 公司信息 */
.company-info {
  display: flex;
  align-items: center;
  margin-bottom: 20rpx;
}
.company-logo {
  width: 80rpx;
  height: 80rpx;
  border-radius: 10rpx;
  margin-right: 20rpx;
}
.company-name {
  font-size: 30rpx;
  font-weight: 500;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}
.company-industry {
  font-size: 24rpx;
  color: #999;
}

/* 职位信息 */
.job-info {
  margin-bottom: 20rpx;
}
.job-name {
  font-size: 32rpx;
  color: #333;
  font-weight: 500;
  display: block;
  margin-bottom: 15rpx;
}
.job-tags {
  display: flex;
  gap: 15rpx;
}
.tag {
  font-size: 24rpx;
  padding: 5rpx 15rpx;
  border-radius: 8rpx;
}
.tag.salary {
  color: #FF5722;
  background-color: rgba(255, 87, 34, 0.1);
}
.tag.city, .tag.experience {
  color: #666;
  background-color: #f5f7fa;
}

/* 投递状态与操作 */
.job-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.pending-tag {
  font-size: 24rpx;
  color: #36D1DC;
}
.action-btns {
  display: flex;
  gap: 15rpx;
}
.detail-btn {
  background-color: #f5f7fa;
  color: #666;
  border-radius: 8rpx;
  padding: 0 20rpx;
  height: 50rpx;
  line-height: 50rpx;
  font-size: 24rpx;
}
.cancel-btn {
  background-color: #fff;
  color: #FF5722;
  border: 1px solid #FF5722;
  border-radius: 8rpx;
  padding: 0 20rpx;
  height: 50rpx;
  line-height: 50rpx;
  font-size: 24rpx;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 120rpx 0;
}
.empty-img {
  width: 220rpx;
  height: 220rpx;
  opacity: 0.5;
  margin-bottom: 30rpx;
}
.empty-text {
  font-size: 28rpx;
  color: #999;
  margin-bottom: 40rpx;
}
.go-search-btn {
  background-color: #36D1DC;
  color: #fff;
  border-radius: 40rpx;
  padding: 0 40rpx;
  height: 80rpx;
  line-height: 80rpx;
  font-size: 28rpx;
  border: none;
}
</style>