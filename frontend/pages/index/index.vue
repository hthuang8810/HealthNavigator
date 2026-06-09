<template>
  <view class="app-shell top-safe home-page">
    <view class="hero glass-card">
      <view class="capsule">Trusted Digital Care</view>
      <text class="hero-title">把 AI 问诊、就医决策和健康管理放进一个安静好用的首页。</text>
      <text class="hero-desc">
        参考 Apple 的克制层次和美国数字医疗产品的信息组织方式，我们把高频入口做得更清晰、更轻、更值得信任。
      </text>
      <view class="hero-actions">
        <button class="primary-btn hero-btn" @click="goAiConsult">立即开始问诊</button>
        <button class="secondary-btn hero-btn" @click="previewSearch">搜索健康问题</button>
      </view>
      <view class="hero-metrics">
        <view class="metric-card">
          <text class="metric-value">24/7</text>
          <text class="metric-label">AI 分诊在线</text>
        </view>
        <view class="metric-card">
          <text class="metric-value">Top 3</text>
          <text class="metric-label">知识检索响应</text>
        </view>
        <view class="metric-card">
          <text class="metric-value">1 min</text>
          <text class="metric-label">快速进入咨询</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card quick-panel">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Care Access</text>
          <view class="section-title">核心服务入口</view>
        </view>
      </view>
      <view class="quick-grid">
        <view class="quick-item ai" @click="goAiConsult">
          <text class="quick-icon">AI</text>
          <text class="quick-name">AI 问诊</text>
          <text class="quick-note">描述症状并获得分诊建议</text>
        </view>
        <view class="quick-item job" @click="goFindJob">
          <text class="quick-icon">JD</text>
          <text class="quick-name">医疗求职</text>
          <text class="quick-note">按城市、岗位与经验筛选</text>
        </view>
        <view class="quick-item hospital" @click="goNearbyHospitals">
          <text class="quick-icon">ER</text>
          <text class="quick-name">附近医院</text>
          <text class="quick-note">查看周边医疗机构列表</text>
        </view>
        <view class="quick-item drug" @click="goDrugQuery">
          <text class="quick-icon">RX</text>
          <text class="quick-name">药品查询</text>
          <text class="quick-note">浏览常用药与服用提示</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card article-panel">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Guides</text>
          <view class="section-title">今日健康内容</view>
        </view>
        <text class="section-link" @click="showNewsDetail(0)">查看推荐</text>
      </view>
      <view class="article-list">
        <view class="article-card" v-for="(item, index) in newsList" :key="item.id" @click="showNewsDetail(index)">
          <image :src="item.imgUrl" mode="aspectFill" class="article-image"></image>
          <view class="article-copy">
            <text class="article-tag">{{ item.category }}</text>
            <text class="article-title">{{ item.title }}</text>
            <text class="article-summary">{{ item.summary }}</text>
            <text class="article-time">{{ item.time }}</text>
          </view>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card doctor-panel">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Recommended</text>
          <view class="section-title">推荐医生</view>
        </view>
      </view>
      <view class="doctor-list">
        <view class="doctor-card" v-for="doctor in doctorList" :key="doctor.name">
          <image :src="doctor.avatar" mode="aspectFill" class="doctor-avatar"></image>
          <view class="doctor-main">
            <view class="doctor-head">
              <text class="doctor-name">{{ doctor.name }}</text>
              <text class="doctor-badge">{{ doctor.level }}</text>
            </view>
            <text class="doctor-info">{{ doctor.department }} · {{ doctor.hospital }}</text>
            <view class="doctor-tags">
              <text class="doctor-tag" v-for="tag in doctor.tags" :key="tag">{{ tag }}</text>
            </view>
          </view>
        </view>
      </view>
    </view>

    <view class="article-modal" v-if="showNewsDetailBox" @click="closeNewsDetail">
      <view class="article-modal-card" @click.stop>
        <view class="modal-top">
          <text class="modal-tag">{{ currentNews.category }}</text>
          <text class="modal-close" @click="closeNewsDetail">关闭</text>
        </view>
        <text class="modal-title">{{ currentNews.title }}</text>
        <image :src="currentNews.imgUrl" mode="aspectFill" class="modal-image"></image>
        <scroll-view scroll-y class="modal-scroll">
          <text class="modal-summary">{{ currentNews.summary }}</text>
          <view class="modal-paragraphs">
            <text class="modal-paragraph" v-for="(paragraph, index) in currentNews.content" :key="index">{{ paragraph }}</text>
          </view>
          <text class="modal-time">{{ currentNews.time }}</text>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      newsList: [
        {
          id: 1,
          category: '夏季护理',
          imgUrl: '/static/zhuye/zhongshu.jpg',
          title: '高温天气如何预防中暑',
          summary: '从补水、出行时间到重点人群防护，整理成一份更容易执行的提醒清单。',
          time: '2 小时前',
          content: [
            '尽量避免在中午到下午四点之间长时间停留在高温环境里，外出时优先寻找阴凉和通风位置。',
            '及时补充水分与电解质，不要等到明显口渴才喝水，老人、儿童和慢病人群更需要提前预防。',
            '如果出现头晕、恶心、心慌等中暑先兆，应立刻休息、降温，并在必要时尽快就医。'
          ]
        },
        {
          id: 2,
          category: '运动医学',
          imgUrl: '/static/zhuye/gjss.png',
          title: '科学运动，减少关节负担',
          summary: '热身、强度控制、鞋服选择和恢复动作，都是保护关节的关键环节。',
          time: '5 小时前',
          content: [
            '运动前先用 5 到 10 分钟完成热身，帮助关节和肌肉逐渐进入状态。',
            '增加运动量时要循序渐进，尤其是跑步、跳跃等高冲击项目，更要留出恢复窗口。',
            '一旦出现持续性疼痛，应暂停训练并评估原因，避免把短期不适拖成损伤。'
          ]
        },
        {
          id: 3,
          category: '儿童保健',
          imgUrl: '/static/zhuye/jzym.jpeg',
          title: '儿童疫苗接种时间点速览',
          summary: '把 0 到 6 岁常见接种节点整理成清晰版本，方便家长快速查阅。',
          time: '昨天',
          content: [
            '出生后、1 月龄、2 月龄到 6 岁之间，会按节点完成乙肝、脊灰、百白破等基础免疫。',
            '不同地区接种门诊的安排会有差异，实际时间应以当地疾控中心和接种门诊通知为准。',
            '如果遇到漏种或推迟，建议尽快咨询专业门诊完成补种计划。'
          ]
        }
      ],
      doctorList: [
        {
          avatar: '/static/zhuye/1.jpg',
          name: '张医生',
          department: '心内科',
          hospital: '市第一人民医院',
          level: '主任医师',
          tags: ['10 年经验', '慢病管理', '高血压']
        },
        {
          avatar: '/static/zhuye/2.jpg',
          name: '李医生',
          department: '儿科',
          hospital: '省立儿童医院',
          level: '副主任医师',
          tags: ['呼吸系统', '儿童常见病', '线上随访']
        }
      ],
      showNewsDetailBox: false,
      currentNews: {}
    }
  },
  onShow() {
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
    previewSearch() {
      uni.showToast({
        title: '搜索入口将在首页重构后接入',
        icon: 'none'
      })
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
    goNearbyHospitals() {
      uni.navigateTo({
        url: '/pages/hospital/hospital'
      })
    },
    goDrugQuery() {
      uni.navigateTo({
        url: '/pages/drug/drug'
      })
    },
    showNewsDetail(index) {
      this.currentNews = this.newsList[index]
      this.showNewsDetailBox = true
    },
    closeNewsDetail() {
      this.showNewsDetailBox = false
    }
  }
}
</script>

<style scoped>
.home-page {
  padding-bottom: 160rpx;
}

.hero {
  padding: 34rpx 28rpx;
  border-radius: 34rpx;
  margin-bottom: var(--page-gap);
  position: relative;
  overflow: hidden;
}

.hero::before {
  content: '';
  position: absolute;
  right: -80rpx;
  top: -50rpx;
  width: 280rpx;
  height: 280rpx;
  background: radial-gradient(circle, rgba(99, 199, 188, 0.34), rgba(99, 199, 188, 0));
}

.hero-title {
  display: block;
  margin-top: 24rpx;
  font-size: 46rpx;
  line-height: 1.22;
  font-weight: 650;
  color: var(--text-primary);
}

.hero-desc {
  display: block;
  margin-top: 22rpx;
  font-size: 26rpx;
  line-height: 1.65;
  color: var(--text-secondary);
  max-width: 620rpx;
}

.hero-actions {
  display: flex;
  gap: 18rpx;
  flex-wrap: wrap;
  margin-top: 30rpx;
}

.hero-btn {
  min-width: 210rpx;
}

.hero-metrics {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14rpx;
  margin-top: 34rpx;
}

.metric-card {
  padding: 20rpx 18rpx;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(15, 118, 110, 0.08);
}

.metric-card:last-child {
  grid-column: span 2;
}

.metric-value {
  display: block;
  font-size: 34rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.metric-label {
  display: block;
  margin-top: 8rpx;
  font-size: 22rpx;
  line-height: 1.5;
  color: var(--text-tertiary);
}

.quick-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16rpx;
}

.quick-item {
  border-radius: 24rpx;
  padding: 22rpx;
  min-height: 188rpx;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.6);
}

.quick-item.ai {
  background: linear-gradient(160deg, #e6fbf7 0%, #f8fffd 100%);
}

.quick-item.job {
  background: linear-gradient(160deg, #f8f3ea 0%, #fffdfa 100%);
}

.quick-item.hospital {
  background: linear-gradient(160deg, #edf8ff 0%, #fbfeff 100%);
}

.quick-item.drug {
  background: linear-gradient(160deg, #eef7f3 0%, #fbfefc 100%);
}

.quick-icon {
  width: 64rpx;
  height: 64rpx;
  border-radius: 20rpx;
  background: rgba(16, 35, 29, 0.06);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  font-weight: 700;
  color: var(--brand-primary);
}

.quick-name {
  display: block;
  margin-top: 22rpx;
  font-size: 30rpx;
  font-weight: 600;
  color: var(--text-primary);
}

.quick-note {
  display: block;
  margin-top: 12rpx;
  font-size: 22rpx;
  line-height: 1.55;
  color: var(--text-secondary);
}

.section-link {
  font-size: 24rpx;
  color: var(--brand-primary);
}

.article-list,
.doctor-list {
  display: flex;
  flex-direction: column;
  gap: 22rpx;
}

.article-card,
.doctor-card {
  display: flex;
  gap: 18rpx;
  border-radius: 24rpx;
  padding: 16rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.article-image {
  width: 168rpx;
  min-width: 168rpx;
  height: 168rpx;
  border-radius: 20rpx;
}

.article-copy,
.doctor-main {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.article-tag,
.modal-tag {
  color: var(--brand-primary);
  font-size: 22rpx;
  letter-spacing: 2rpx;
}

.article-title {
  margin-top: 14rpx;
  font-size: 28rpx;
  line-height: 1.4;
  font-weight: 600;
  color: var(--text-primary);
}

.article-summary {
  margin-top: 10rpx;
  font-size: 23rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.article-time {
  margin-top: auto;
  padding-top: 16rpx;
  font-size: 22rpx;
  color: var(--text-tertiary);
}

.doctor-avatar {
  width: 112rpx;
  min-width: 112rpx;
  height: 112rpx;
  border-radius: 22rpx;
}

.doctor-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16rpx;
}

.doctor-name {
  font-size: 28rpx;
  font-weight: 600;
  color: var(--text-primary);
}

.doctor-badge {
  padding: 10rpx 18rpx;
  border-radius: 999rpx;
  background: var(--brand-accent);
  color: var(--brand-primary);
  font-size: 22rpx;
}

.doctor-info {
  margin-top: 12rpx;
  font-size: 22rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.doctor-tags {
  display: flex;
  gap: 12rpx;
  flex-wrap: wrap;
  margin-top: 14rpx;
}

.doctor-tag {
  padding: 8rpx 16rpx;
  border-radius: 999rpx;
  background: #f2f7f5;
  color: var(--text-secondary);
  font-size: 22rpx;
}

.article-modal {
  position: fixed;
  inset: 0;
  background: rgba(8, 22, 18, 0.38);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 30rpx;
  z-index: 999;
}

.article-modal-card {
  width: 100%;
  max-height: 88vh;
  background: rgba(255, 255, 255, 0.96);
  border-radius: 30rpx;
  padding: 24rpx;
}

.modal-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-close {
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.modal-title {
  display: block;
  margin-top: 20rpx;
  font-size: 34rpx;
  line-height: 1.35;
  font-weight: 600;
  color: var(--text-primary);
}

.modal-image {
  width: 100%;
  height: 280rpx;
  border-radius: 22rpx;
  margin-top: 24rpx;
}

.modal-scroll {
  max-height: 46vh;
  margin-top: 24rpx;
}

.modal-summary,
.modal-paragraph {
  display: block;
  font-size: 27rpx;
  line-height: 1.8;
  color: var(--text-secondary);
}

.modal-paragraphs {
  display: flex;
  flex-direction: column;
  gap: 18rpx;
  margin-top: 20rpx;
}

.modal-time {
  display: block;
  margin-top: 24rpx;
  font-size: 22rpx;
  color: var(--text-tertiary);
}
</style>
