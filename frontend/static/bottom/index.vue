<template>
  <view class="index-container">
    <!-- 顶部搜索栏 -->
    <view class="search-bar">
      <view class="search-box">
        <text class="search-icon">🔍</text>
        <text class="search-text">搜索疾病、症状、医生...</text>
      </view>
    </view>
    
    <!-- 快捷功能区 -->
    <view class="quick-functions">
      <view class="function-item" @click="goAiConsult">
        <view class="icon-box ai-icon">
          <text class="icon">🤖</text>
        </view>
        <text class="text">AI问诊</text>
      </view>
      <view class="function-item" @click="goFindJob">
        <view class="icon-box job-icon">
          <text class="icon">💼</text>
        </view>
        <text class="text">求职招聘</text>
      </view>
      <view class="function-item">
        <view class="icon-box hospital-icon">
          <text class="icon">🏥</text>
        </view>
        <text class="text">附近医院</text>
      </view>
      <view class="function-item">
        <view class="icon-box drug-icon">
          <text class="icon">💊</text>
        </view>
        <text class="text">药品查询</text>
      </view>
    </view>
    
    <!-- 健康资讯 -->
    <view class="health-news">
      <view class="section-title">
        <text class="title">健康资讯</text>
        <text class="more">更多</text>
      </view>
      
      <view class="news-list">
        <view class="news-item" v-for="(item, index) in newsList" :key="index">
          <image :src="item.imgUrl" mode="widthFix" class="news-img"></image>
          <view class="news-content">
            <text class="news-title">{{ item.title }}</text>
            <text class="news-time">{{ item.time }}</text>
          </view>
        </view>
      </view>
    </view>
    
    <!-- 推荐医生 -->
    <view class="recommend-doctors">
      <view class="section-title">
        <text class="title">推荐医生</text>
        <text class="more">更多</text>
      </view>
      
      <view class="doctor-list">
        <view class="doctor-item" v-for="(doctor, index) in doctorList" :key="index">
          <image :src="doctor.avatar" mode="widthFix" class="doctor-avatar"></image>
          <view class="doctor-info">
            <text class="doctor-name">{{ doctor.name }}</text>
            <text class="doctor-department">{{ doctor.department }}</text>
            <text class="doctor-hospital">{{ doctor.hospital }}</text>
            <view class="doctor-tags">
              <text class="tag" v-for="(tag, i) in doctor.tags" :key="i">{{ tag }}</text>
            </view>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      // 健康资讯列表
      newsList: [
        {
          imgUrl: '/static/zhuye/zhongshu.jpg',
          title: '夏季如何预防中暑？这些知识点要牢记',
          time: '2小时前'
        },
        {
          imgUrl: '/static/zhuye/gjss.png',
          title: '科学运动，远离关节损伤',
          time: '5小时前'
        },
        {
          imgUrl: '/static/zhuye/jzym.jpeg',
          title: '儿童疫苗接种时间表，家长收藏好',
          time: '昨天'
        }
      ],
      // 推荐医生列表
      doctorList: [
        {
          avatar: '/static/zhuye/doctor1.webp',
          name: '张医生',
          department: '内科',
          hospital: '市第一人民医院',
          tags: ['主任医师', '10年经验', '擅长心血管疾病']
        },
        {
          avatar: '/static/zhuye/doctor2.webp',
          name: '李医生',
          department: '儿科',
          hospital: '省立儿童医院',
          tags: ['副主任医师', '8年经验', '擅长儿童呼吸系统疾病']
        }
      ]
    }
  },
  onShow() {
    // 检查登录状态
    this.checkLogin()
  },
  methods: {
    checkLogin() {
      const token = uni.getStorageSync('token')
      if (!token) {
        uni.navigateTo({
          url: '/pages/login/login'
        })
      }
    },
    goAiConsult() {
      uni.navigateTo({
        url: '/pages/ai-consult/ai-consult'
      })
    },
    goFindJob() {
      uni.navigateTo({
        url: '/pages/job/job'
      })
    }
  }
}
</script>

<style scoped>
.index-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}

/* 搜索栏 */
.search-bar {
  padding: 20rpx 30rpx;
  background-color: #36D1DC;
}

.search-box {
  display: flex;
  align-items: center;
  background-color: #fff;
  border-radius: 60rpx;
  padding: 20rpx 30rpx;
}

.search-icon {
  font-size: 32rpx;
  color: #999;
  margin-right: 15rpx;
}

.search-text {
  font-size: 30rpx;
  color: #999;
  flex: 1;
}

/* 快捷功能区 */
.quick-functions {
  display: flex;
  flex-wrap: wrap;
  padding: 30rpx 20rpx;
  background-color: #fff;
  margin: 20rpx 0;
  border-radius: 20rpx;
}

.function-item {
  width: 25%;
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 20rpx;
}

.icon-box {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 15rpx;
}

.ai-icon {
  background-color: #e6f7ff;
}

.job-icon {
  background-color: #fff2e8;
}

.hospital-icon {
  background-color: #f6ffed;
}

.drug-icon {
  background-color: #fff0f0;
}

.icon {
  font-size: 50rpx;
}

.ai-icon .icon {
  color: #1890ff;
}

.job-icon .icon {
  color: #fa8c16;
}

.hospital-icon .icon {
  color: #52c41a;
}

.drug-icon .icon {
  color: #f5222d;
}

.function-item .text {
  font-size: 28rpx;
  color: #333;
}

/* 通用标题样式 */
.section-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 30rpx;
}

.title {
  font-size: 34rpx;
  font-weight: bold;
  color: #333;
}

.more {
  font-size: 28rpx;
  color: #36D1DC;
}

/* 健康资讯 */
.health-news {
  background-color: #fff;
  margin-bottom: 20rpx;
  border-radius: 20rpx;
  overflow: hidden;
}

.news-list {
  padding: 0 30rpx 30rpx;
}

.news-item {
  display: flex;
  margin-bottom: 30rpx;
  border-bottom: 1px solid #f5f5f5;
  padding-bottom: 20rpx;
}

.news-item:last-child {
  border-bottom: none;
}

.news-img {
  width: 200rpx;
  height: 140rpx;
  border-radius: 10rpx;
  margin-right: 20rpx;
}

.news-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.news-title {
  font-size: 30rpx;
  color: #333;
  line-height: 40rpx;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.news-time {
  font-size: 24rpx;
  color: #999;
}

/* 推荐医生 */
.recommend-doctors {
  background-color: #fff;
  border-radius: 20rpx;
  overflow: hidden;
  margin-bottom: 120rpx;
}

.doctor-list {
  padding: 0 30rpx 30rpx;
}

.doctor-item {
  display: flex;
  margin-bottom: 30rpx;
  padding-bottom: 20rpx;
  border-bottom: 1px solid #f5f5f5;
}

.doctor-item:last-child {
  border-bottom: none;
}

.doctor-avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  margin-right: 20rpx;
}

.doctor-info {
  flex: 1;
}

.doctor-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 5rpx;
}

.doctor-department, .doctor-hospital {
  font-size: 26rpx;
  color: #666;
  display: block;
  margin-bottom: 5rpx;
}

.doctor-tags {
  display: flex;
  flex-wrap: wrap;
  margin-top: 10rpx;
}

.tag {
  font-size: 24rpx;
  color: #36D1DC;
  background-color: #e6f7ff;
  padding: 5rpx 15rpx;
  border-radius: 20rpx;
  margin-right: 10rpx;
  margin-bottom: 10rpx;
}
</style>
    