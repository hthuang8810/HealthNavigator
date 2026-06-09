<template>
  <view class="app-shell top-safe jobs-page">
    <view class="jobs-hero glass-card">
      <text class="capsule">Medical Career Network</text>
      <text class="jobs-title">把医疗岗位做成更值得浏览的精选目录，而不是一串拥挤列表。</text>
      <text class="jobs-desc">
        你可以按城市、岗位类型和经验筛选，也可以直接从精选卡片里进入更详细的信息预览。
      </text>
      <view class="jobs-stats">
        <view class="jobs-stat">
          <text class="jobs-stat-value">{{ displayJobs.length }}</text>
          <text class="jobs-stat-label">当前岗位</text>
        </view>
        <view class="jobs-stat">
          <text class="jobs-stat-value">4</text>
          <text class="jobs-stat-label">覆盖方向</text>
        </view>
        <view class="jobs-stat">
          <text class="jobs-stat-value">精选</text>
          <text class="jobs-stat-label">医疗行业机会</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card filter-panel">
      <view class="search-bar">
        <input
          class="search-input"
          type="text"
          placeholder="搜索岗位、医院、科室或技能方向"
          v-model="searchKey"
          confirm-type="search"
          @confirm="searchJobs"
        />
        <button class="primary-btn search-btn" @click="searchJobs">搜索</button>
      </view>
      <view class="filter-row">
        <view class="filter-chip" @click="showCityFilter">
          <text class="filter-label">{{ selectedCity || '城市' }}</text>
        </view>
        <view class="filter-chip" @click="showTypeFilter">
          <text class="filter-label">{{ selectedType || '岗位类型' }}</text>
        </view>
        <view class="filter-chip" @click="showExpFilter">
          <text class="filter-label">{{ selectedExp || '经验要求' }}</text>
        </view>
      </view>
    </view>

    <view class="page-panel solid-card list-panel">
      <view class="section-title-row">
        <view>
          <text class="section-eyebrow">Curated Roles</text>
          <view class="section-title">岗位推荐</view>
        </view>
      </view>

      <view class="job-list">
        <view class="job-card" v-for="job in displayJobs" :key="job.id" @click="goJobDetail(job)">
          <view class="job-card-top">
            <view>
              <text class="job-title">{{ job.title }}</text>
              <text class="job-company">{{ job.companyName }} · {{ job.companyType }}</text>
            </view>
            <text class="job-salary">{{ job.salary }}</text>
          </view>

          <view class="job-card-main">
            <image :src="job.companyLogo" mode="aspectFill" class="job-logo"></image>
            <view class="job-meta">
              <text class="job-meta-line">{{ job.address }}</text>
              <text class="job-meta-line">发布时间 · {{ job.publishTime }}</text>
            </view>
          </view>

          <view class="job-tags">
            <text class="job-tag" v-for="tag in job.tags" :key="tag">{{ tag }}</text>
          </view>
        </view>

        <view v-if="displayJobs.length === 0" class="empty-card">
          <text class="empty-title">暂时没有匹配岗位</text>
          <text class="empty-desc">试试切换筛选条件，或直接清空搜索后查看全部结果。</text>
        </view>
      </view>

      <button class="secondary-btn load-btn" @click="loadMore">加载更多</button>
    </view>

    <view class="job-modal" v-if="selectedJob" @click="closeJobDetail">
      <view class="job-modal-card" @click.stop>
        <view class="job-modal-top">
          <text class="job-modal-tag">Job Detail</text>
          <text class="job-modal-close" @click="closeJobDetail">关闭</text>
        </view>
        <text class="job-modal-title">{{ selectedJob.title }}</text>
        <text class="job-modal-subtitle">{{ selectedJob.companyName }} · {{ selectedJob.companyType }}</text>
        <view class="job-modal-grid">
          <view class="job-modal-item">
            <text class="job-modal-label">薪资</text>
            <text class="job-modal-value">{{ selectedJob.salary }}</text>
          </view>
          <view class="job-modal-item">
            <text class="job-modal-label">地点</text>
            <text class="job-modal-value">{{ selectedJob.address }}</text>
          </view>
          <view class="job-modal-item">
            <text class="job-modal-label">发布时间</text>
            <text class="job-modal-value">{{ selectedJob.publishTime }}</text>
          </view>
        </view>
        <view class="job-tags modal-tags">
          <text class="job-tag" v-for="tag in selectedJob.tags" :key="tag">{{ tag }}</text>
        </view>
        <text class="job-modal-desc">
          该项目当前没有独立的岗位详情页，所以这里提供了轻量详情预览，避免点击后跳转到不存在的页面。
        </text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      searchKey: '',
      selectedCity: '',
      selectedType: '',
      selectedExp: '',
      selectedJob: null,
      jobList: [
        {
          id: 1,
          title: '内科医生',
          salary: '15k-25k',
          companyLogo: '/static/qiuzhi/qzneike.webp',
          companyName: '市第一人民医院',
          companyType: '公立医院',
          tags: ['本科起', '2-3 年', '全职'],
          address: '北京市海淀区',
          publishTime: '3 天前'
        },
        {
          id: 2,
          title: '儿科医师',
          salary: '12k-20k',
          companyLogo: '/static/qiuzhi/qzerke.webp',
          companyName: '省立儿童医院',
          companyType: '公立医院',
          tags: ['硕士优先', '1-2 年', '全职'],
          address: '上海市静安区',
          publishTime: '1 周前'
        },
        {
          id: 3,
          title: '护理师',
          salary: '8k-12k',
          companyLogo: '/static/qiuzhi/qzhushi.png',
          companyName: '康复专科医院',
          companyType: '私立医院',
          tags: ['大专起', '经验不限', '轮班'],
          address: '广州市天河区',
          publishTime: '2 天前'
        }
      ]
    }
  },
  computed: {
    displayJobs() {
      return this.jobList.filter((job) => {
        const keyword = this.searchKey.trim().toLowerCase()
        const matchedKeyword = !keyword || [job.title, job.companyName, job.address, job.companyType, ...job.tags]
          .join(' ')
          .toLowerCase()
          .includes(keyword)
        const matchedCity = !this.selectedCity || this.selectedCity === '全国' || job.address.includes(this.selectedCity)
        const matchedType = !this.selectedType || this.selectedType === '全部类型' || job.title.includes(this.selectedType)
        const matchedExp = !this.selectedExp || this.selectedExp === '不限' || job.tags.some((tag) => tag.includes(this.selectedExp))
        return matchedKeyword && matchedCity && matchedType && matchedExp
      })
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
    searchJobs() {
      uni.showToast({
        title: this.searchKey ? `已为你筛选“${this.searchKey}”` : '已展示全部岗位',
        icon: 'none'
      })
    },
    showCityFilter() {
      const itemList = ['全国', '北京', '上海', '广州', '深圳', '杭州', '南京']
      uni.showActionSheet({
        itemList,
        success: (res) => {
          this.selectedCity = itemList[res.tapIndex]
        }
      })
    },
    showTypeFilter() {
      const itemList = ['全部类型', '医生', '护理', '技师', '行政']
      uni.showActionSheet({
        itemList,
        success: (res) => {
          this.selectedType = itemList[res.tapIndex]
        }
      })
    },
    showExpFilter() {
      const itemList = ['不限', '应届', '1-3 年', '3-5 年', '5 年以上']
      uni.showActionSheet({
        itemList,
        success: (res) => {
          this.selectedExp = itemList[res.tapIndex]
        }
      })
    },
    goJobDetail(job) {
      this.selectedJob = job
    },
    closeJobDetail() {
      this.selectedJob = null
    },
    loadMore() {
      uni.showLoading({
        title: '加载中...'
      })

      setTimeout(() => {
        uni.hideLoading()
        this.jobList = this.jobList.concat([
          {
            id: 4,
            title: '外科医生',
            salary: '18k-30k',
            companyLogo: '/static/qiuzhi/qzwaike.png',
            companyName: '市第一人民医院',
            companyType: '公立医院',
            tags: ['博士优先', '5 年以上', '全职'],
            address: '北京市朝阳区',
            publishTime: '5 天前'
          },
          {
            id: 5,
            title: '医学影像技师',
            salary: '10k-15k',
            companyLogo: '/static/qiuzhi/qzyxjishi.jpg',
            companyName: '省立儿童医院',
            companyType: '公立医院',
            tags: ['本科起', '1-3 年', '全职'],
            address: '上海市浦东新区',
            publishTime: '1 天前'
          }
        ])

        uni.showToast({
          title: '已补充更多岗位',
          icon: 'none'
        })
      }, 800)
    }
  }
}
</script>

<style scoped>
.jobs-page {
  padding-bottom: 160rpx;
}

.jobs-hero {
  border-radius: 34rpx;
  padding: 32rpx 28rpx;
  margin-bottom: var(--page-gap);
}

.jobs-title {
  display: block;
  margin-top: 24rpx;
  font-size: 44rpx;
  line-height: 1.22;
  font-weight: 650;
  color: var(--text-primary);
}

.jobs-desc {
  display: block;
  margin-top: 18rpx;
  font-size: 25rpx;
  line-height: 1.65;
  color: var(--text-secondary);
}

.jobs-stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14rpx;
  margin-top: 30rpx;
}

.jobs-stat {
  border-radius: 22rpx;
  padding: 20rpx 18rpx;
  background: rgba(255, 255, 255, 0.72);
}

.jobs-stat:last-child {
  grid-column: span 2;
}

.jobs-stat-value {
  display: block;
  font-size: 32rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.jobs-stat-label {
  display: block;
  margin-top: 8rpx;
  font-size: 22rpx;
  line-height: 1.5;
  color: var(--text-tertiary);
}

.search-bar {
  display: flex;
  gap: 16rpx;
}

.search-input {
  flex: 1;
  height: 80rpx;
  border-radius: 999rpx;
  background: #f7fbfa;
  padding: 0 28rpx;
  font-size: 27rpx;
}

.search-btn {
  min-width: 130rpx;
}

.filter-row {
  display: flex;
  gap: 14rpx;
  flex-wrap: wrap;
  margin-top: 20rpx;
}

.filter-chip {
  height: 62rpx;
  padding: 0 26rpx;
  border-radius: 999rpx;
  display: flex;
  align-items: center;
  background: #f3f7f6;
  border: 1px solid rgba(15, 118, 110, 0.08);
}

.filter-label {
  font-size: 24rpx;
  color: var(--text-secondary);
}

.job-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.job-card {
  padding: 22rpx;
  border-radius: 24rpx;
  background: linear-gradient(180deg, #ffffff, #f9fcfb);
  border: 1px solid var(--brand-line);
}

.job-card-top,
.job-card-main {
  display: flex;
  justify-content: space-between;
  gap: 20rpx;
}

.job-title {
  display: block;
  font-size: 30rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.job-company {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  color: var(--text-secondary);
}

.job-salary {
  font-size: 30rpx;
  font-weight: 650;
  color: #c26a2e;
}

.job-card-main {
  align-items: center;
  margin-top: 22rpx;
}

.job-logo {
  width: 84rpx;
  min-width: 84rpx;
  height: 84rpx;
  border-radius: 20rpx;
}

.job-meta {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.job-meta-line {
  font-size: 24rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.job-tags {
  display: flex;
  gap: 12rpx;
  flex-wrap: wrap;
  margin-top: 22rpx;
}

.job-tag {
  padding: 10rpx 16rpx;
  border-radius: 999rpx;
  background: #eff5f3;
  color: var(--text-secondary);
  font-size: 22rpx;
}

.empty-card {
  padding: 36rpx 10rpx 20rpx;
  text-align: center;
}

.empty-title {
  display: block;
  font-size: 32rpx;
  color: var(--text-primary);
}

.empty-desc {
  display: block;
  margin-top: 14rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-tertiary);
}

.load-btn {
  width: 100%;
  margin-top: 28rpx;
}

.job-modal {
  position: fixed;
  inset: 0;
  background: rgba(9, 20, 16, 0.34);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 30rpx;
  z-index: 999;
}

.job-modal-card {
  width: 100%;
  background: rgba(255, 255, 255, 0.98);
  border-radius: 30rpx;
  padding: 26rpx;
}

.job-modal-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.job-modal-tag {
  font-size: 22rpx;
  letter-spacing: 2rpx;
  color: var(--brand-primary);
}

.job-modal-close {
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.job-modal-title {
  display: block;
  margin-top: 18rpx;
  font-size: 34rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.job-modal-subtitle {
  display: block;
  margin-top: 12rpx;
  font-size: 26rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.job-modal-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12rpx;
  margin-top: 24rpx;
}

.job-modal-item {
  padding: 20rpx;
  border-radius: 22rpx;
  background: #f5faf9;
}

.job-modal-label {
  display: block;
  font-size: 22rpx;
  color: var(--text-tertiary);
}

.job-modal-value {
  display: block;
  margin-top: 8rpx;
  font-size: 26rpx;
  line-height: 1.5;
  color: var(--text-primary);
}

.modal-tags {
  margin-top: 18rpx;
}

.job-modal-desc {
  display: block;
  margin-top: 22rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-secondary);
}
</style>
