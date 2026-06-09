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
      <view class="function-item" @click="goNearbyHospitals">
        <view class="icon-box hospital-icon">
          <text class="icon">🏥</text>
        </view>
        <text class="text">附近医院</text>
      </view>
      <view class="function-item" @click="goDrugQuery">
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
        <view class="news-item" v-for="(item, index) in newsList" :key="index" @click="showNewsDetail(index)">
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
    
    <!-- 健康资讯详情弹窗 -->
    <view class="news-detail-modal" v-if="showNewsDetailBox" @click="closeNewsDetail">
      <view class="modal-content" @click.stop>
        <view class="modal-header">
          <text class="modal-title">{{ currentNews.title }}</text>
          <view class="close-btn" @click="closeNewsDetail">×</view>
        </view>
        <view class="modal-body">
          <image :src="currentNews.imgUrl" mode="widthFix" class="detail-img"></image>
          <view class="detail-content" v-if="currentNews.id === 1">
            <p>夏季气温高，湿度大，容易发生中暑。以下是一些预防中暑的重要知识点：</p>
            <p>1. 避免长时间在高温环境下活动，尤其是中午10点至下午4点之间</p>
            <p>2. 外出时做好防晒措施，戴帽子、太阳镜，涂抹防晒霜</p>
            <p>3. 穿着宽松、透气的棉质衣物，利于汗液蒸发散热</p>
            <p>4. 及时补充水分，多喝淡盐水或运动饮料，不要等口渴了才喝水</p>
            <p>5. 饮食清淡，多吃富含维生素的水果蔬菜，避免高脂辛辣食物</p>
            <p>6. 保证充足睡眠，增强身体抵抗力</p>
            <p>7. 老年人、儿童、孕妇以及患有慢性疾病的人群更易中暑，应特别注意防护</p>
            <p>8. 如出现头晕、恶心、心慌等中暑先兆，应立即转移到阴凉通风处休息</p>
          </view>
          <view class="detail-content" v-if="currentNews.id === 2">
            <p>科学运动可以增强体质，但不当运动容易造成关节损伤。以下是保护关节的运动要点：</p>
            <p>1. 运动前务必进行5-10分钟热身，活动开关节，提高关节灵活性</p>
            <p>2. 选择适合自己的运动强度，避免突然增加运动量或强度</p>
            <p>3. 跑步、跳跃等高强度运动时，选择有良好缓冲的运动鞋</p>
            <p>4. 避免长时间保持同一姿势或重复同一动作，减少关节磨损</p>
            <p>5. 加强关节周围肌肉锻炼，增强关节稳定性（如膝关节可练靠墙静蹲）</p>
            <p>6. 运动后进行拉伸放松，帮助肌肉恢复，减轻关节压力</p>
            <p>7. 出现关节疼痛应立即停止运动，严重时及时就医</p>
            <p>8. 肥胖人群应控制体重，减轻膝关节等负重关节的负担</p>
          </view>
          <view class="detail-content" v-if="currentNews.id === 3">
            <p>儿童疫苗接种是预防传染病的重要手段，以下是0-6岁儿童疫苗接种时间表：</p>
            <p>1. 出生时：卡介苗、乙肝疫苗第一针</p>
            <p>2. 1月龄：乙肝疫苗第二针</p>
            <p>3. 2月龄：脊灰灭活疫苗第一针</p>
            <p>4. 3月龄：脊灰减毒活疫苗第一针、百白破疫苗第一针</p>
            <p>5. 4月龄：脊灰减毒活疫苗第二针、百白破疫苗第二针</p>
            <p>6月龄：百白破疫苗第三针、乙肝疫苗第三针、A群流脑疫苗第一针</p>
            <p>7月龄：手足口病疫苗第一针（自愿自费）</p>
            <p>8月龄：麻风疫苗第一针、乙脑减毒活疫苗第一针</p>
            <p>9月龄：A群流脑疫苗第二针</p>
            <p>18月龄：百白破疫苗第四针、麻腮风疫苗第一针、甲肝减毒活疫苗第一针</p>
            <p>2岁：乙脑减毒活疫苗第二针</p>
            <p>3岁：A+C群流脑疫苗第一针</p>
            <p>4岁：脊灰减毒活疫苗第三针</p>
            <p>6岁：白破疫苗第一针、A+C群流脑疫苗第二针</p>
            <p>注：具体接种时间请以当地疾控中心和接种门诊安排为准。</p>
          </view>
          <view class="detail-time">{{ currentNews.time }}</view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      // 健康资讯列表（增加了id用于区分不同资讯）
      newsList: [
        {
          id: 1,
          imgUrl: '/static/zhuye/zhongshu.jpg',
          title: '夏季如何预防中暑？这些知识点要牢记',
          time: '2小时前'
        },
        {
          id: 2,
          imgUrl: '/static/zhuye/gjss.png',
          title: '科学运动，远离关节损伤',
          time: '5小时前'
        },
        {
          id: 3,
          imgUrl: '/static/zhuye/jzym.jpeg',
          title: '儿童疫苗接种时间表，家长收藏好',
          time: '昨天'
        }
      ],
      // 推荐医生列表
      doctorList: [
        {
          avatar: '/static/zhuye/1.jpg',
          name: '张医生',
          department: '内科',
          hospital: '市第一人民医院',
          tags: ['主任医师', '10年经验', '擅长心血管疾病']
        },
        {
          avatar: '/static/zhuye/2.jpg',
          name: '李医生',
          department: '儿科',
          hospital: '省立儿童医院',
          tags: ['副主任医师', '8年经验', '擅长儿童呼吸系统疾病']
        }
      ],
      // 控制详情弹窗显示
      showNewsDetailBox: false,
      // 当前显示的新闻详情
      currentNews: null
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
      uni.switchTab({
        url: '/pages/ai-consult/ai-consult'
      })
    },
    goFindJob() {
      uni.switchTab({
        url: '/pages/job/job'
      })
    },
    // 跳转附近医院页面
    goNearbyHospitals() {
      uni.navigateTo({
        url: '/pages/hospital/hospital'
      })
    },
    // 药品查询跳转方法
    goDrugQuery() {
      uni.navigateTo({
        url: '/pages/drug/drug'
      })
    },
    // 显示新闻详情
    showNewsDetail(index) {
      // 设置当前要显示的新闻
      this.currentNews = this.newsList[index];
      // 显示详情弹窗
      this.showNewsDetailBox = true;
      // 禁止背景滚动
      uni.pageScrollTo({
        scrollTop: 0,
        duration: 0
      });
      document.body.style.overflow = 'hidden';
    },
    // 关闭新闻详情
    closeNewsDetail() {
      this.showNewsDetailBox = false;
      // 恢复背景滚动
      document.body.style.overflow = '';
    }
  }
}
</script>

<style scoped>
/* 样式部分保持不变 */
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
  cursor: pointer;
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

/* 新闻详情弹窗样式 */
.news-detail-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9999;
  padding: 30rpx;
}

.modal-content {
  width: 100%;
  max-width: 800rpx;
  background-color: #fff;
  border-radius: 20rpx;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
}

.modal-header {
  padding: 30rpx;
  border-bottom: 1px solid #f5f5f5;
  position: relative;
}

.modal-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
  text-align: center;
  display: block;
  line-height: 50rpx;
}

.close-btn {
  position: absolute;
  right: 30rpx;
  top: 30rpx;
  font-size: 40rpx;
  color: #999;
  width: 50rpx;
  height: 50rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-body {
  flex: 1;
  overflow-y: auto;
  padding: 30rpx;
}

.detail-img {
  width: 100%;
  height: auto;
  border-radius: 10rpx;
  margin-bottom: 30rpx;
}

.detail-content {
  font-size: 30rpx;
  color: #333;
  line-height: 50rpx;
}

.detail-content p {
  margin-bottom: 20rpx;
}

.detail-time {
  font-size: 26rpx;
  color: #999;
  text-align: right;
  margin-top: 30rpx;
  padding-top: 20rpx;
  border-top: 1px solid #f5f5f5;
}
</style>
