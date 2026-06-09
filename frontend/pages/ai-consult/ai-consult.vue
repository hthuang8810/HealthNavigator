<template>
  <view class="consult-page">
    <view class="app-shell top-safe consult-shell">
      <view class="consult-header glass-card">
        <view class="header-row">
          <view class="header-left" @click="show_model">
            <text class="header-pill">History</text>
            <text class="header-link">历史对话</text>
          </view>
          <view class="header-center">
            <text class="header-title">AI 问诊助手</text>
            <text class="header-subtitle">RAG 支持的分诊与健康建议</text>
          </view>
          <view class="header-right">
            <text class="header-status">在线</text>
          </view>
        </view>
      </view>

      <scroll-view
        class="chat-board"
        :class="{ 'chat-board-empty': arr.length === 0 && !isLoading }"
        :scroll-y="arr.length > 0"
        :scroll-into-view="scrollIntoView"
      >
        <view v-if="arr.length === 0 && !isLoading" class="empty-state-wrap">
          <view class="welcome-card glass-card">
          <text class="welcome-kicker">Thoughtful digital triage</text>
          <text class="welcome-title">从症状描述开始，让对话像一位冷静、专业的分诊助手。</text>
          <text class="welcome-desc">
            你可以直接输入症状、用药问题或就医顾虑。系统会结合知识库内容给出整理后的建议。
          </text>
            <view class="suggestion-list">
              <view
                v-for="item in suggestedPrompts"
                :key="item"
                class="suggestion-chip"
                @click="quickAsk(item)"
              >
                {{ item }}
              </view>
            </view>
          </view>
        </view>

        <view v-if="isLoading" class="loading-card solid-card">
          <text class="loading-title">正在加载对话记录</text>
          <text class="loading-desc">稍等片刻，我们正在恢复这段问诊上下文。</text>
        </view>

        <view class="message-list" v-if="arr.length > 0">
          <view v-for="(el, index) in arr" :id="'msg-' + index" :key="index" class="message-row">
            <view class="message-wrap ai-wrap" v-if="el.flag === 1 || el.flag === 2 || el.flag === 3">
              <image class="avatar" :src="el.touxiang" mode="aspectFill"></image>
              <view class="message-card ai-card" :class="{ 'media-card': el.flag !== 1 }">
                <zeromarkdownview v-if="el.flag === 1" class="message-content" :markdown="el.text"></zeromarkdownview>
                <image v-else-if="el.flag === 2" class="message-media" :src="el.img" mode="widthFix"></image>
                <video v-else class="message-media" :src="el.v" controls></video>
              </view>
            </view>

            <view class="message-wrap user-wrap" v-else>
              <view class="message-card user-card" :class="{ 'media-card': el.flag !== 4 }">
                <text v-if="el.flag === 4" class="user-text">{{ el.text }}</text>
                <image v-else-if="el.flag === 5" class="message-media" :src="el.img" mode="widthFix"></image>
                <video v-else class="message-media" :src="el.v" controls></video>
              </view>
              <image class="avatar" :src="el.touxiang" mode="aspectFill"></image>
            </view>
          </view>
        </view>
      </scroll-view>

      <view class="composer glass-card">
        <view class="composer-top">
          <text class="composer-title">描述你的症状、用药顾虑或就医问题</text>
          <text class="composer-note">更完整的描述通常会得到更好的分诊结果</text>
        </view>
        <view class="composer-bar">
          <view class="tool-btn" @click="get_img">上传图片</view>
          <input
            class="composer-input"
            type="text"
            v-model="msg"
            placeholder="例如：发热两天，伴随咳嗽和喉咙痛，是否需要就医？"
            confirm-type="send"
            @confirm="send"
          />
          <button class="primary-btn send-btn" @click="send">发送</button>
        </view>
      </view>
    </view>

    <view class="history-mask" v-if="ishow" @click="hidde_model">
      <view class="history-drawer" @click.stop>
        <view class="drawer-head">
          <view>
            <text class="drawer-title">历史对话</text>
            <text class="drawer-subtitle">选择一次咨询，继续查看完整上下文</text>
          </view>
          <text class="drawer-close" @click="hidde_model">关闭</text>
        </view>
        <scroll-view scroll-y class="drawer-list">
          <view v-if="history_arr.length === 0" class="drawer-empty">
            <text class="drawer-empty-title">还没有历史会话</text>
            <text class="drawer-empty-desc">开始一次问诊后，这里会自动生成会话记录。</text>
          </view>
          <view
            v-for="item in history_arr"
            :key="item.id"
            class="drawer-item"
            @click="check_subjcet(item.id)"
          >
            <text class="drawer-item-title">{{ formatTitle(item.title) }}</text>
            <text class="drawer-item-meta">点击恢复对话</text>
          </view>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script>
import zeromarkdownview from '@/uni_modules/zero-markdown-view/components/zero-markdown-view/zero-markdown-view.vue'
import { nextTick } from 'vue'

const ASSISTANT_AVATAR = '/static/ai/assistant-avatar.png'
const USER_AVATAR = '/static/ai/user-avatar.png'

export default {
  components: {
    zeromarkdownview
  },
  data() {
    return {
      subjectid: 0,
      ishow: false,
      msg: '',
      history_arr: [],
      arr: [],
      isLoading: false,
      scrollIntoView: '',
      suggestedPrompts: [
        '我最近反复头痛，需要注意什么？',
        '发烧伴随咳嗽两天，应该怎么处理？',
        '胃不舒服，饭后反酸，是否需要就医？'
      ]
    }
  },
  onLoad() {
    this.loadHistoryList()
  },
  methods: {
    formatTitle(title) {
      if (!title) {
        return '未命名对话'
      }
      return String(title).replace(/\s+/g, ' ').trim() || '未命名对话'
    },
    quickAsk(text) {
      this.msg = text
      this.send()
    },
    scrollToBottom() {
      nextTick(() => {
        this.scrollIntoView = `msg-${Math.max(this.arr.length - 1, 0)}`
      })
    },
    loadHistoryList() {
      uni.request({
        url: 'http://localhost:8001/get_subject',
        method: 'GET',
        success: (res) => {
          if (res.data && res.data.code === 0) {
            this.history_arr = res.data.data || []
          } else {
            uni.showToast({
              title: res.data?.message || '获取历史列表失败',
              icon: 'none'
            })
          }
        },
        fail: () => {
          uni.showToast({
            title: '网络错误，无法获取历史列表',
            icon: 'none'
          })
        }
      })
    },
    check_subjcet(id) {
      if (!id || isNaN(id)) {
        uni.showToast({
          title: '无效的会话 ID',
          icon: 'none'
        })
        return
      }

      this.isLoading = true
      this.arr = []
      this.subjectid = Number(id)
      this.hidde_model()

      uni.request({
        url: 'http://localhost:8001/get_chatcontent_at_subjectid',
        data: {
          subjectid: this.subjectid
        },
        method: 'GET',
        success: (res) => {
          if (res.data && res.data.code === 0) {
            this.parseChatData(res.data.data || [])
          } else {
            uni.showToast({
              title: res.data?.message || '获取聊天记录失败',
              icon: 'none'
            })
          }
        },
        fail: () => {
          uni.showToast({
            title: '网络错误，无法获取聊天记录',
            icon: 'none'
          })
        },
        complete: () => {
          this.isLoading = false
        }
      })
    },
    parseChatData(chatData) {
      if (!Array.isArray(chatData) || chatData.length === 0) {
        uni.showToast({
          title: '该对话暂无记录',
          icon: 'none'
        })
        return
      }

      this.arr = chatData.map((item) => {
        const isUser = item.name === 'user' || item.name === 'users'
        return {
          touxiang: isUser ? USER_AVATAR : ASSISTANT_AVATAR,
          flag: isUser ? 4 : 1,
          text: item.text || ''
        }
      })

      this.scrollToBottom()
    },
    hidde_model() {
      this.ishow = false
    },
    show_model() {
      this.loadHistoryList()
      this.ishow = true
    },
    async send() {
      const chattext = (this.msg || '').trim()
      if (!chattext) {
        return
      }

      this.msg = ''
      this.arr.push({
        flag: 4,
        touxiang: USER_AVATAR,
        text: chattext
      })
      this.scrollToBottom()

      const cleanSubjectId = Number(this.subjectid) || 0

      try {
        const res = await fetch(`http://localhost:8001/stream?subjectid=${cleanSubjectId}&text=${encodeURIComponent(chattext)}`)
        const reader = res.body.getReader()
        const decoder = new TextDecoder('utf-8')
        let count = 0

        while (true) {
          const chunk = await reader.read()
          if (chunk.done) {
            break
          }

          const chunkText = decoder.decode(chunk.value, { stream: true })

          if (count === 0) {
            this.subjectid = Number(chunkText.split('||')[0]) || this.subjectid
            count += 1
          } else if (count === 1) {
            this.arr.push({
              flag: 1,
              touxiang: ASSISTANT_AVATAR,
              text: chunkText
            })
            count += 1
            this.scrollToBottom()
          } else if (this.arr.length > 0) {
            this.arr[this.arr.length - 1].text += chunkText
            this.scrollToBottom()
          }
        }

        this.loadHistoryList()
      } catch (error) {
        console.error('发送消息失败:', error)
        uni.showToast({
          title: '发送失败',
          icon: 'none'
        })
      }
    },
    get_img() {
      uni.chooseImage({
        count: 1,
        sourceType: ['album', 'camera'],
        success: (result) => {
          const imgPath = result.tempFilePaths[0]
          this.arr.push({
            flag: 5,
            touxiang: USER_AVATAR,
            img: imgPath
          })
          this.scrollToBottom()
        }
      })
    }
  }
}
</script>

<style scoped>
.consult-page {
  min-height: 100vh;
  background:
    radial-gradient(circle at top right, rgba(99, 199, 188, 0.16), rgba(99, 199, 188, 0) 30%),
    linear-gradient(180deg, #f7fbfa 0%, #edf4f2 100%);
}

.consult-shell {
  min-height: 100vh;
  padding-bottom: 36rpx;
  display: flex;
  flex-direction: column;
  gap: 24rpx;
}

.consult-header {
  padding: 20rpx 22rpx;
  border-radius: 28rpx;
}

.header-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20rpx;
}

.header-left,
.header-right {
  width: 124rpx;
}

.header-left {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.header-pill {
  font-size: 20rpx;
  letter-spacing: 3rpx;
  color: var(--brand-primary);
}

.header-link {
  font-size: 26rpx;
  color: var(--text-primary);
}

.header-center {
  flex: 1;
  text-align: center;
}

.header-title {
  display: block;
  font-size: 30rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.header-subtitle {
  display: block;
  margin-top: 8rpx;
  font-size: 20rpx;
  color: var(--text-tertiary);
}

.header-right {
  display: flex;
  justify-content: flex-end;
}

.header-status {
  padding: 12rpx 18rpx;
  border-radius: 999rpx;
  background: rgba(15, 118, 110, 0.12);
  color: var(--brand-primary);
  font-size: 22rpx;
}

.chat-board {
  flex: 1;
  min-height: 0;
}

.chat-board-empty {
  overflow: hidden;
}

.empty-state-wrap {
  min-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 4rpx 0;
}

.chat-board-empty .welcome-card {
  width: 100%;
  padding: 22rpx;
}

.chat-board-empty .welcome-title {
  font-size: 38rpx;
  line-height: 1.2;
}

.chat-board-empty .welcome-desc {
  font-size: 23rpx;
  line-height: 1.55;
  margin-top: 14rpx;
}

.chat-board-empty .suggestion-list {
  margin-top: 20rpx;
  gap: 12rpx;
}

.chat-board-empty .suggestion-chip {
  padding: 16rpx 18rpx;
  font-size: 24rpx;
  line-height: 1.5;
}

.welcome-card,
.loading-card {
  border-radius: 28rpx;
  padding: 26rpx;
}

.welcome-kicker {
  display: block;
  font-size: 22rpx;
  letter-spacing: 3rpx;
  color: var(--brand-primary);
}

.welcome-title {
  display: block;
  margin-top: 20rpx;
  font-size: 42rpx;
  line-height: 1.24;
  font-weight: 650;
  color: var(--text-primary);
}

.welcome-desc,
.loading-desc {
  display: block;
  margin-top: 18rpx;
  font-size: 25rpx;
  line-height: 1.65;
  color: var(--text-secondary);
}

.suggestion-list {
  display: flex;
  flex-direction: column;
  gap: 14rpx;
  margin-top: 24rpx;
}

.suggestion-chip {
  padding: 20rpx 22rpx;
  border-radius: 22rpx;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid rgba(15, 118, 110, 0.1);
  color: var(--text-primary);
  font-size: 26rpx;
  line-height: 1.6;
}

.loading-title {
  display: block;
  font-size: 32rpx;
  font-weight: 600;
  color: var(--text-primary);
}

.message-list {
  display: flex;
  flex-direction: column;
  gap: 22rpx;
  padding-bottom: 10rpx;
}

.message-row {
  width: 100%;
}

.message-wrap {
  display: flex;
  gap: 18rpx;
  align-items: flex-start;
}

.user-wrap {
  justify-content: flex-end;
}

.avatar {
  width: 60rpx;
  height: 60rpx;
  border-radius: 18rpx;
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid rgba(255, 255, 255, 0.88);
  box-shadow: 0 8rpx 20rpx rgba(16, 35, 29, 0.12);
}

.message-card {
  max-width: 520rpx;
  padding: 20rpx 22rpx;
  border-radius: 24rpx;
}

.ai-card {
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid rgba(15, 118, 110, 0.08);
  box-shadow: 0 16rpx 34rpx rgba(16, 35, 29, 0.06);
}

.user-card {
  background: linear-gradient(135deg, #0f766e, #1e6e77);
  box-shadow: 0 16rpx 34rpx rgba(15, 118, 110, 0.18);
}

.media-card {
  padding: 12rpx;
}

.message-content,
.user-text {
  font-size: 26rpx;
  line-height: 1.68;
  color: var(--text-primary);
}

.user-text {
  color: #ffffff;
}

.message-media {
  width: 100%;
  border-radius: 22rpx;
}

.composer {
  padding: 22rpx;
  border-radius: 28rpx;
}

.composer-top {
  margin-bottom: 18rpx;
}

.composer-title {
  display: block;
  font-size: 26rpx;
  font-weight: 600;
  color: var(--text-primary);
}

.composer-note {
  display: block;
  margin-top: 8rpx;
  font-size: 22rpx;
  color: var(--text-tertiary);
}

.composer-bar {
  display: flex;
  align-items: center;
  gap: 12rpx;
}

.tool-btn {
  padding: 0 24rpx;
  height: 74rpx;
  border-radius: 999rpx;
  background: rgba(255, 255, 255, 0.92);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  color: var(--text-secondary);
  border: 1px solid rgba(16, 35, 29, 0.08);
}

.composer-input {
  flex: 1;
  height: 74rpx;
  border-radius: 999rpx;
  background: rgba(255, 255, 255, 0.9);
  padding: 0 28rpx;
  font-size: 27rpx;
  color: var(--text-primary);
}

.send-btn {
  min-width: 124rpx;
}

.history-mask {
  position: fixed;
  inset: 0;
  z-index: 999;
  background: rgba(9, 19, 17, 0.32);
  display: flex;
  justify-content: flex-start;
}

.history-drawer {
  width: 620rpx;
  height: 100vh;
  background: rgba(251, 255, 254, 0.96);
  padding: calc(var(--status-bar-height) + 26rpx) 24rpx 24rpx;
  box-shadow: 24rpx 0 60rpx rgba(16, 35, 29, 0.12);
  display: flex;
  flex-direction: column;
}

.drawer-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20rpx;
  margin-bottom: 28rpx;
}

.drawer-title {
  display: block;
  font-size: 38rpx;
  font-weight: 650;
  color: var(--text-primary);
}

.drawer-subtitle {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  line-height: 1.6;
  color: var(--text-tertiary);
}

.drawer-close {
  font-size: 24rpx;
  color: var(--text-tertiary);
}

.drawer-list {
  flex: 1;
  min-height: 0;
}

.drawer-empty {
  padding: 32rpx 10rpx;
}

.drawer-empty-title {
  display: block;
  font-size: 30rpx;
  color: var(--text-primary);
}

.drawer-empty-desc {
  display: block;
  margin-top: 10rpx;
  font-size: 24rpx;
  line-height: 1.7;
  color: var(--text-tertiary);
}

.drawer-item {
  padding: 24rpx 22rpx;
  border-radius: 26rpx;
  background: #ffffff;
  border: 1px solid rgba(15, 118, 110, 0.08);
  margin-bottom: 16rpx;
}

.drawer-item-title {
  display: block;
  font-size: 28rpx;
  line-height: 1.5;
  color: var(--text-primary);
}

.drawer-item-meta {
  display: block;
  margin-top: 10rpx;
  font-size: 22rpx;
  color: var(--text-tertiary);
}
</style>
