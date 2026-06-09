<template>
  <view class="job-container">
    <view class="search-box">
      <text class="search-icon">🔍</text>
      <input 
        type="text" 
        placeholder="搜索职位、医院、科室..." 
        v-model="searchKey"
      />
      <button class="search-btn" @click="searchJobs">搜索</button>
    </view>
    
    <view class="filter-bar">
      <view class="filter-item" @click="showCityFilter">
        <text>{{ selectedCity || '城市' }}</text>
        <text class="arrow">▼</text>
      </view>
      <view class="filter-item" @click="showTypeFilter">
        <text>{{ selectedType || '职位类型' }}</text>
        <text class="arrow">▼</text>
      </view>
      <view class="filter-item" @click="showExpFilter">
        <text>{{ selectedExp || '工作经验' }}</text>
        <text class="arrow">▼</text>
      </view>
    </view>
    
    <view class="job-list">
      <view class="job-item" v-for="(job, index) in jobList" :key="index" @click="goJobDetail(job)">
        <view class="job-header">
          <text class="job-title">{{ job.title }}</text>
          <text class="salary">{{ job.salary }}</text>
        </view>
        
        <view class="job-company">
          <image :src="job.companyLogo" mode="widthFix" class="company-logo"></image>
          <view class="company-info">
            <text class="company-name">{{ job.companyName }}</text>
            <text class="company-type">{{ job.companyType }}</text>
          </view>
        </view>
        
        <view class="job-tags">
          <text class="tag" v-for="(tag, i) in job.tags" :key="i">{{ tag }}</text>
        </view>
        
        <view class="job-footer">
          <text class="job-address">{{ job.address }}</text>
          <text class="publish-time">{{ job.publishTime }}</text>
        </view>
      </view>
    </view>
    
    <!-- 加载更多 -->
    <view class="load-more" @click="loadMore">
      加载更多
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
      jobList: [
        {
          id: 1,
          title: '内科医生',
          salary: '15k-25k',
          companyLogo: '/static/qiuzhi/qzneike.webp',
          companyName: '市第一人民医院',
          companyType: '公立医院',
          tags: ['博士', '2-3年', '全职'],
          address: '北京市海淀区',
          publishTime: '3天前'
        },
        {
          id: 2,
          title: '儿科医师',
          salary: '12k-20k',
          companyLogo: '/static/qiuzhi/qzerke.webp',
          companyName: '省立儿童医院',
          companyType: '公立医院',
          tags: ['硕士', '1-2年', '全职'],
          address: '上海市静安区',
          publishTime: '1周前'
        },
        {
          id: 3,
          title: '护士',
          salary: '8k-12k',
          companyLogo: '/static/qiuzhi/qzhushi.png',
          companyName: '私立康复医院',
          companyType: '私立医院',
          tags: ['研究生', '不限', '全职'],
          address: '广州市天河区',
          publishTime: '2天前'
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
    searchJobs() {
      // 搜索功能实现
      uni.showToast({
        title: `搜索：${this.searchKey}`,
        icon: 'none'
      })
    },
    showCityFilter() {
      // 城市筛选
      uni.showActionSheet({
        itemList: ['全国', '北京', '上海', '广州', '深圳','浙江','南京','黑龙江','福建'],
        success: (res) => {
          this.selectedCity = ['全国', '北京', '上海', '广州', '深圳'][res.tapIndex]
        }
      })
    },
    showTypeFilter() {
      // 职位类型筛选
      uni.showActionSheet({
        itemList: ['全部类型', '医生', '护士', '技师', '行政'],
        success: (res) => {
          this.selectedType = ['全部类型', '医生', '护士', '技师', '行政'][res.tapIndex]
        }
      })
    },
    showExpFilter() {
      // 工作经验筛选
      uni.showActionSheet({
        itemList: ['不限', '应届毕业生', '1-3年', '3-5年', '5年以上'],
        success: (res) => {
          this.selectedExp = ['不限', '应届毕业生', '1-3年', '3-5年', '5年以上'][res.tapIndex]
        }
      })
    },
    goJobDetail(job) {
      // 跳转到职位详情
      uni.navigateTo({
        url: `/pages/job-detail/job-detail?id=${job.id}`
      })
    },
    loadMore() {
      // 加载更多职位
      uni.showLoading({ title: '加载中...' })
      
      // 模拟加载更多
      setTimeout(() => {
        uni.hideLoading()
        
        // 模拟新数据
        const newJobs = [
          {
            id: 4,
            title: '外科医生',
            salary: '18k-30k',
            companyLogo: '/static/qiuzhi/qzwaike.png',
            companyName: '市第一人民医院',
            companyType: '公立医院',
            tags: ['博士', '5年以上', '全职'],
            address: '北京市海淀区',
            publishTime: '5天前'
          },
          {
            id: 5,
            title: '医学影像技师',
            salary: '10k-15k',
            companyLogo: '/static/qiuzhi/qzyxjishi.jpg',
            companyName: '省立儿童医院',
            companyType: '公立医院',
            tags: ['硕士', '1-3年', '全职'],
            address: '上海市静安区',
            publishTime: '1天前'
          }
        ]
        
        this.jobList = [...this.jobList, ...newJobs]
      }, 1000)
    }
  }
}
</script>

<style scoped>
.job-container {
  min-height: 100vh;
  background-color: #f5f7fa;
  padding-bottom: 120rpx;
}

.search-box {
  display: flex;
  align-items: center;
  padding: 20rpx 30rpx;
  background-color: #fff;
  border-bottom: 1px solid #f5f5f5;
}

.search-icon {
  font-size: 32rpx;
  color: #999;
  margin-right: 15rpx;
}

.search-box input {
  flex: 1;
  height: 70rpx;
  background-color: #f5f5f5;
  border-radius: 35rpx;
  padding: 0 20rpx;
  font-size: 30rpx;
}

.search-btn {
  width: 120rpx;
  height: 70rpx;
  line-height: 70rpx;
  background-color: #36D1DC;
  color: #fff;
  border-radius: 35rpx;
  font-size: 30rpx;
  margin-left: 20rpx;
  padding: 0;
}

.filter-bar {
  display: flex;
  background-color: #fff;
  border-bottom: 1px solid #f5f5f5;
}

.filter-item {
  flex: 1;
  height: 90rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 30rpx;
  color: #333;
  position: relative;
}

.arrow {
  font-size: 24rpx;
  margin-left: 5rpx;
  color: #999;
}

.filter-item::after {
  content: '';
  position: absolute;
  right: 0;
  top: 20rpx;
  height: 50rpx;
  width: 1px;
  background-color: #f5f5f5;
}

.filter-item:last-child::after {
  display: none;
}

.job-list {
  padding: 20rpx 30rpx;
}

.job-item {
  background-color: #fff;
  border-radius: 15rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
}

.job-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20rpx;
}

.job-title {
  font-size: 34rpx;
  font-weight: bold;
  color: #333;
}

.salary {
  font-size: 32rpx;
  color: #FF5722;
  font-weight: bold;
}

.job-company {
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

.company-info {
  display: flex;
  flex-direction: column;
}

.company-name {
  font-size: 30rpx;
  color: #333;
  margin-bottom: 5rpx;
}

.company-type {
  font-size: 26rpx;
  color: #666;
}

.job-tags {
  display: flex;
  flex-wrap: wrap;
  margin-bottom: 20rpx;
}

.tag {
  font-size: 24rpx;
  color: #666;
  background-color: #f5f5f5;
  padding: 5rpx 15rpx;
  border-radius: 20rpx;
  margin-right: 15rpx;
  margin-bottom: 10rpx;
}

.job-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.job-address, .publish-time {
  font-size: 26rpx;
  color: #999;
}

.load-more {
  text-align: center;
  padding: 20rpx 0;
  font-size: 30rpx;
  color: #36D1DC;
  margin-top: 20rpx;
}
</style>
    