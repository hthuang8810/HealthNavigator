<template>
  <view class="consult-container">
    <!-- 顶部标题栏 -->
    <view class="nav-bar">
      <text class="nav-title">我的问诊</text>
    </view>

    <!-- 问诊状态筛选 -->
    <view class="filter-tabs">
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 0 }"
        @click="activeTab = 0"
      >
        待接诊
      </view>
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 1 }"
        @click="activeTab = 1"
      >
        已完成
      </view>
      <view 
        class="filter-tab" 
        :class="{ active: activeTab === 2 }"
        @click="activeTab = 2"
      >
        已取消
      </view>
    </view>

    <!-- 问诊列表（按状态切换） -->
    <view class="consult-list">
      <!-- 待接诊列表 -->
      <view v-if="activeTab === 0">
        <view class="consult-item" v-for="(item, index) in pendingConsult" :key="index">
          <view class="doctor-info">
            <image :src="item.doctorAvatar" class="doctor-avatar" mode="widthFix"></image>
            <view class="doctor-name">{{ item.doctorName }}</view>
            <view class="doctor-department">{{ item.doctorDept }}</view>
          </view>
          <view class="consult-content">
            <view class="consult-time">问诊时间：{{ item.consultTime }}</view>
            <view class="consult-status">状态：<text class="pending">待医生接诊</text></view>
          </view>
          <button class="check-btn" @click="goConsultDetail(item.id)">查看详情</button>
        </view>
        <!-- 空状态 -->
        <view class="empty-state" v-if="pendingConsult.length === 0">
          <image src="/static/my/empty-consult.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无待接诊的问诊</text>
          <button class="go-consult-btn" @click="goStartConsult">立即问诊</button>
        </view>
      </view>

      <!-- 已完成列表 -->
      <view v-else-if="activeTab === 1">
        <view class="consult-item" v-for="(item, index) in finishedConsult" :key="index">
          <view class="doctor-info">
            <image :src="item.doctorAvatar" class="doctor-avatar" mode="widthFix"></image>
            <view class="doctor-name">{{ item.doctorName }}</view>
            <view class="doctor-department">{{ item.doctorDept }}</view>
          </view>
          <view class="consult-content">
            <view class="consult-time">问诊时间：{{ item.consultTime }}</view>
            <view class="consult-status">状态：<text class="finished">已完成</text></view>
          </view>
          <button class="check-btn" @click="goConsultDetail(item.id)">查看详情</button>
        </view>
        <view class="empty-state" v-if="finishedConsult.length === 0">
          <image src="/static/my/empty-consult.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无已完成的问诊</text>
        </view>
      </view>

      <!-- 已取消列表 -->
      <view v-else-if="activeTab === 2">
        <view class="empty-state">
          <image src="/static/my/empty-consult.png" class="empty-img" mode="widthFix"></image>
          <text class="empty-text">暂无已取消的问诊</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      activeTab: 0, // 0=待接诊，1=已完成，2=已取消
      // 修复：补全待接诊数据的所有属性
      pendingConsult: [
        {
          id: 1001,
          doctorAvatar: "/static/my/doctor1.webp", // 确保图片路径与项目实际路径一致
          doctorName: "张医生",
          doctorDept: "内科-消化科",
          consultTime: "2024-10-05 14:30",
        },
      ],
      // 修复：补全已完成数据的 doctorAvatar 属性及对象闭合
      finishedConsult: [
        {
          id: 1002,
          doctorAvatar: "/static/my/doctor2.webp", // 补充完整图片路径
          doctorName: "李医生",
          doctorDept: "儿科-常见病",
          consultTime: "2024-10-01 09:15",
        },
      ],
    };
  },
  methods: {
    // 跳转到问诊详情页（可根据需求扩展详情页逻辑）
    goConsultDetail(consultId) {
      uni.showToast({
        title: `查看问诊ID:${consultId}的详情`,
        icon: "none",
        duration: 1500
      });
      // 实际项目中可跳转至详情页，示例：
      // uni.navigateTo({
      //   url: `/pages/consult-detail/consult-detail?id=${consultId}`
      // });
    },
    // 跳转到“立即问诊”页面（可扩展问诊发起逻辑）
    goStartConsult() {
      uni.navigateTo({
        url: "/pages/start-consult/start-consult",
        animationType: "slide-in-right",
        animationDuration: 300
      });
    },
  },
};
</script>

<style scoped>
/* 容器基础样式 */
.consult-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

/* 标题栏样式 */
.nav-bar {
  height: 100rpx;
  line-height: 100rpx;
  padding: 0 30rpx;
  background-color: #fff;
  border-bottom: 1px solid #f1f1f1;
  box-sizing: border-box;
}
.nav-title {
  font-size: 34rpx;
  font-weight: 600;
  color: #333;
}

/* 筛选标签样式 */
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
/* 激活态样式 */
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

/* 问诊列表样式 */
.consult-list {
  padding: 20rpx;
  box-sizing: border-box;
}
.consult-item {
  background-color: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
}

/* 医生信息样式 */
.doctor-info {
  display: flex;
  align-items: center;
}
.doctor-avatar {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  margin-right: 20rpx;
}
.doctor-name {
  font-size: 30rpx;
  font-weight: 500;
  color: #333;
  margin-bottom: 5rpx;
}
.doctor-department {
  font-size: 24rpx;
  color: #666;
}

/* 问诊内容样式 */
.consult-content {
  flex: 1;
  margin: 0 30rpx;
}
.consult-time {
  font-size: 26rpx;
  color: #666;
  margin-bottom: 10rpx;
}
.consult-status {
  font-size: 26rpx;
  color: #666;
}
/* 状态文本颜色 */
.pending {
  color: #FF9800; /* 待接诊-橙色 */
}
.finished {
  color: #4CAF50; /* 已完成-绿色 */
}

/* 按钮样式 */
.check-btn {
  background-color: #36D1DC;
  color: #fff;
  border-radius: 30rpx;
  padding: 0 25rpx;
  height: 60rpx;
  line-height: 60rpx;
  font-size: 26rpx;
  border: none;
}

/* 空状态样式 */
.empty-state {
  text-align: center;
  padding: 100rpx 0;
}
.empty-img {
  width: 200rpx;
  height: 200rpx;
  margin-bottom: 30rpx;
  opacity: 0.5;
}
.empty-text {
  font-size: 28rpx;
  color: #999;
  margin-bottom: 40rpx;
}
.go-consult-btn {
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