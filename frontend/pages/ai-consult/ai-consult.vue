<template>
	<view class="container">
		<!-- 顶部状态栏和导航条 -->
		<view class="top">
			<view class="status-bar"></view>
			<view class="navbar">
				<view class="nav-left" @click="show_model">
					<image class="more-icon" src="/static/ai/more.png" mode="widthFix"></image>
					<text class="nav-text">历史对话</text>
				</view>
				<view class="nav-center">智能问诊</view>
				<view class="nav-right">
					<image class="close-icon"  mode="widthFix"></image>
				</view>
			</view>
		</view>
		
		<!-- 聊天面板 -->
		<scroll-view class="content" scroll-y="true" :scroll-top="scrollTop" ref="scrollView">
			<!-- 时间分割线 - 示例 -->
			<view class="time-divider" v-if="arr.length > 0">
				<text>今天</text>
			</view>
			
			<!-- 空状态提示 -->
			<view v-if="arr.length === 0 && !isLoading" class="empty-tip">
				<image src="/static/ai/empty-chat.png" mode="widthFix" class="empty-img"></image>
				<text class="empty-text"></text>
				<text class="empty-subtext"></text>
			</view>
			
			<!-- 加载中提示 -->
			<view v-if="isLoading" class="loading-tip">
				<view class="lo ader"></view>
				<text>加载中...</text>
			</view>
			
			<view class="message-list">
				<view v-for="(el, index) in arr" :key="index" class="message-item">
					<!-- AI消息 -->
					<view class="left-message" v-if="el.flag==1">
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
						<view class="message-bubble ai-bubble">
							<zeromarkdownview class="message-content" :markdown="el.text"></zeromarkdownview>
							<view class="triangle ai-triangle"></view>
						</view>
					</view>
					
					<!-- AI图片消息 -->
					<view class="left-message" v-else-if="el.flag==2">
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
						<view class="message-bubble ai-bubble media-bubble">
							<image class="message-media" :src="el.img" mode="widthFix"></image>
							<view class="triangle ai-triangle"></view>
						</view>
					</view>
					
					<!-- AI视频消息 -->
					<view class="left-message" v-else-if="el.flag==3">
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
						<view class="message-bubble ai-bubble media-bubble">
							<video class="message-media" :src="el.v" controls></video>
							<view class="triangle ai-triangle"></view>
						</view>
					</view>
					
					<!-- 用户文本消息 -->
					<view class="right-message" v-else-if="el.flag==4">
						<view class="message-bubble user-bubble">
							<view class="message-content">{{el.text}}</view>
							<view class="triangle user-triangle"></view>
						</view>
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
					</view>
					
					<!-- 用户图片消息 -->
					<view class="right-message" v-else-if="el.flag==5">
						<view class="message-bubble user-bubble media-bubble">
							<image class="message-media" :src="el.img" mode="widthFix"></image>
							<view class="triangle user-triangle"></view>
						</view>
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
					</view>
					
					<!-- 用户视频消息 -->
					<view class="right-message" v-else-if="el.flag==6">
						<view class="message-bubble user-bubble media-bubble">
							<video class="message-media" :src="el.v" controls></video>
							<view class="triangle user-triangle"></view>
						</view>
						<image class="avatar" :src="el.touxiang" mode="widthFix"></image>
					</view>
				</view>
			</view>
		</scroll-view>
		
		<!-- 底部操作栏 -->
		<view class="bottombar">
			<view class="input-container">
				<image @click="get_img" src="/static/ai/相机1.png" class="camera-icon" mode="widthFix"></image>
				<input class="chat-input" type="text" v-model="msg" placeholder="请输入您的症状或问题..." />
			</view>
			<view class="send-btn" @click="send">
				<text>发送</text>
			</view>
		</view>

		<!-- 历史对话蒙层 -->
		<view class="modal-mask" v-if="ishow" @click="hidde_model">
			<view class="history-panel" @click.stop>
				<view class="panel-header">
					<text class="panel-title">历史对话</text>
					<image @click="hidde_model" src="/static/ai/close.png" class="panel-close" mode="widthFix"></image>
				</view>
				<view class="panel-content">
					<view v-if="history_arr.length === 0" class="no-history">
						<image src="/static/ai/no-history.png" mode="widthFix" class="no-history-img"></image>
						<text>暂无历史对话</text>
					</view>
					<view 
						v-for="(el, index) in history_arr" 
						:key="el.id" 
						class="history-item" 
						@click.stop="check_subjcet(el.id)"
					>
						<text class="history-title">{{ formatTitle(el.title) }}</text>
						<image src="/static/ai/arrow-right.png" mode="widthFix" class="arrow-icon"></image>
					</view>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
	import zeromarkdownview from "@/uni_modules/zero-markdown-view/components/zero-markdown-view/zero-markdown-view.vue"
	import { nextTick } from 'vue'

	export default {
		onLoad() {
			// 页面加载时获取历史对话列表
			this.loadHistoryList();
		},
		components: {
			zeromarkdownview
		},
		data() {
			return {
				subjectid: 0,
				ishow: false,
				scrollTop: 0, // 滚动位置控制
				msg: "",
				history_arr: [],
				arr: [],
				isLoading: false, // 加载状态
			}
		},
		methods: {
			// 格式化标题，去除多余内容
			formatTitle(title) {
				// 移除标题中可能包含的特殊标记和多余文本
				if (!title) return "未命名对话";
				
				// 简单清洗逻辑，可根据实际情况调整
				let cleanTitle = title.replace();//g, '').trim();
				
				// 如果清洗后为空，使用默认值
				return cleanTitle || "未命名对话";
			},
			
			// 加载历史对话列表
			loadHistoryList() {
				uni.request({
					url: "http://localhost:8001/get_subject",
					method: "GET",
					success: (res) => {
						console.log("历史对话列表:", res);
						if (res.data && res.data.code === 0) {
							this.history_arr = res.data.data || [];
						} else {
							uni.showToast({
								title: res.data?.message || "获取历史列表失败",
								icon: "none"
							});
						}
					},
					fail: () => {
						uni.showToast({
							title: "网络错误，无法获取历史列表",
							icon: "none"
						});
					}
				});
			},
			
			// 点击历史对话加载对应聊天记录
			check_subjcet(id) {
				if (!id || isNaN(id)) {
					uni.showToast({ title: "无效的对话ID", icon: "none" });
					return;
				}
				
				// 1. 显示加载状态，清空现有记录
				this.isLoading = true;
				this.arr = [];
				this.subjectid = Number(id);
				
				// 2. 隐藏历史对话面板
				this.hidde_model();
				
				// 3. 请求对应聊天记录
				uni.request({
					url: "http://localhost:8001/get_chatcontent_at_subjectid",
					data: { subjectid: this.subjectid },
					method: "GET",
					success: (res) => {
						console.log("聊天记录响应:", res);
						
						// 正确解析后端返回格式（res.data.data）
						if (res.data && res.data.code === 0) {
							const chatData = res.data.data || [];
							this.parseChatData(chatData);
						} else {
							uni.showToast({
								title: res.data?.message || "获取聊天记录失败",
								icon: "none"
							});
						}
					},
					fail: () => {
						uni.showToast({
							title: "网络错误，无法获取聊天记录",
							icon: "none"
						});
					},
					complete: () => {
						// 无论成功失败，都关闭加载状态
						this.isLoading = false;
					}
				});
			},
			
			// 解析聊天记录数据并格式化
			parseChatData(chatData) {
				if (!Array.isArray(chatData) || chatData.length === 0) {
					uni.showToast({ title: "该对话暂无记录", icon: "none" });
					return;
				}
				
				// 遍历聊天记录，转换为前端需要的格式
				chatData.forEach(el => {
					// 后端存储的是'users'，前端判断的是'user'，统一匹配
					const isUser = el.name === 'user' || el.name === 'users';
					let obj = {
						touxiang: isUser ? "/static/ai/touxiang1.jpg" : "/static/ai/touxiang2.jpg",
						flag: isUser ? 4 : 1,
						text: el.text || ""
					};
					this.arr.push(obj);
				});
				
				// 确保滚动到底部
				this.scrollToBottom();
			},
			
			// 滚动到最底部
			scrollToBottom() {
				nextTick(() => {
					// 使用大数值确保滚动到底部
					this.scrollTop = 999999;
				});
			},

			get_history() {
				this.loadHistoryList(); // 刷新历史列表
			},
			
			hidde_model() {
				// 添加关闭动画
				this.ishow = false;
			},
			
			show_model() {
				// 添加打开动画
				this.ishow = true;
			},
			
			async send() {
				console.log(this.msg)
				let chattext = this.msg
				if (!chattext.trim()) return; // 空消息不发送
				
				this.msg = ""
				
				// 添加用户消息
				let obj = {
					flag: 4,
					touxiang: "/static/ai/头像2.jpg",
					text: chattext
				}
				this.arr.push(obj)
				this.scrollToBottom();

				// 发送请求
				const cleanSubjectId = Number(this.subjectid) || 0;
				try {
					let res = await fetch(`http://localhost:8001/stream?subjectid=${cleanSubjectId}&text=${encodeURIComponent(chattext)}`)
					const reader = res.body.getReader();
					const decoder = new TextDecoder("utf-8");
					let count = 0
					let subjectIdFromStream = this.subjectid
					
					while (true) {
						let x = await reader.read()
						if (x.done) break;
						
						let x_str = decoder.decode(x.value, { stream: true })
						
						if (count === 0) {
							subjectIdFromStream = x_str.split('||')[0]
							this.subjectid = Number(subjectIdFromStream) || 0
							count++
						}
						else if (count === 1) {
							let obj = {
								flag: 1,
								touxiang: "/static/ai/头像1.jpg",
								text: x_str
							}
							this.arr.push(obj)
							count++
							this.scrollToBottom();
						} else {
							this.arr[this.arr.length - 1].text += x_str
							this.scrollToBottom();
						}
					}
				} catch (e) {
					console.error("发送消息失败:", e);
					uni.showToast({ title: "发送失败", icon: "none" });
				}
			},

			get_img() {
				uni.chooseImage({
					count: 1,
					sourceType: ["album", "camera"],
					success: (f) => {
						let img_path = f.tempFilePaths[0]
						let obj = {
							flag: 5,
							touxiang: "/static/ai/头像1.jpg",
							img: img_path
						}
						this.arr.push(obj)
						this.scrollToBottom();
					}
				})
			}
		}
	}
</script>

<style scoped>
	.container {
		width: 100%;
		min-height: 100vh;
		background-color: #f5f7fa;
		display: flex;
		flex-direction: column;
	}
	
	/* 顶部导航 */
	.top {
		width: 100%;
		background-color: #fff;
		border-bottom: 1px solid #eee;
	}
	
	.status-bar {
		height: var(--status-bar-height);
		width: 100%;
	}
	
	.navbar {
		display: flex;
		justify-content: space-between;
		align-items: center;
		height: 90rpx;
		padding: 0 30rpx;
	}
	
	.nav-left {
		display: flex;
		align-items: center;
		gap: 8rpx;
		position: ;
	}
	
	.more-icon {
		width: 40rpx;
		height: 40rpx;
	}
	
	.nav-text {
		font-size: 28rpx;
		color: #333;
	}
	
	.nav-center {
		font-size: 34rpx;
		font-weight: 500;
		color: #333;
	}
	
	.close-icon {
		width: 36rpx;
		height: 36rpx;
	}
	
	/* 聊天内容区域 */
	.content {
		flex: 1;
		width: 100%;
		padding: 30rpx 20rpx;
		box-sizing: border-box;
		overflow-y: auto;
		background-color: #f5f7fa;
		background-image: url(/static/lunbo3.jpg);
		background-size: cover;
		background-position: center;
	}
	
	.time-divider {
		display: flex;
		justify-content: center;
		margin: 20rpx 0;
	}
	
	.time-divider text {
		font-size: 24rpx;
		color: #999;
		background-color: rgba(255, 255, 255, 0.8);
		padding: 6rpx 18rpx;
		border-radius: 20rpx;
	}
	
	.message-list {
		width: 100%;
	}
	
	.message-item {
		margin-bottom: 30rpx;
	}
	
	.avatar {
		width: 64rpx;
		height: 64rpx;
		border-radius: 12rpx;
		flex-shrink: 0;
	}
	
	.left-message {
		display: flex;
		align-items: flex-start;
		gap: 16rpx;
	}
	
	.right-message {
		display: flex;
		align-items: flex-start;
		justify-content: flex-end;
		gap: 16rpx;
	}
	
	.message-bubble {
		max-width: 560rpx;
		padding: 20rpx 24rpx;
		border-radius: 18rpx;
		position: relative;
		word-break: break-word;
	}
	
	.ai-bubble {
		background-color: #ffffff;
		box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.05);
	}
	
	.user-bubble {
		background-color: #52c41a;
		color: #fff;
	}
	
	.media-bubble {
		padding: 10rpx;
	}
	
	.message-content {
		font-size: 28rpx;
		line-height: 1.6;
	}
	
	.message-media {
		width: 100%;
		border-radius: 12rpx;
	}
	
	.triangle {
		position: absolute;
		width: 0;
		height: 0;
		border-top: 16rpx solid transparent;
		border-bottom: 16rpx solid transparent;
		top: 20rpx;
	}
	
	.ai-triangle {
		left: -16rpx;
		border-right: 16rpx solid #ffffff;
	}
	
	.user-triangle {
		right: -16rpx;
		border-left: 16rpx solid #52c41a;
	}
	
	/* 空状态和加载状态 */
	.empty-tip {
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		padding-top: 200rpx;
		gap: 20rpx;
	}
	
	.empty-img {
		width: 180rpx;
		height: 180rpx;
		opacity: 0.6;
	}
	
	.empty-text {
		font-size: 30rpx;
		color: #666;
	}
	
	.empty-subtext {
		font-size: 26rpx;
		color: #999;
	}
	
	.loading-tip {
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		padding: 100rpx 0;
		gap: 20rpx;
	}
	
	.loader {
		width: 40rpx;
		height: 40rpx;
		border: 4rpx solid #eee;
		border-top-color: #52c41a;
		border-radius: 50%;
		animation: spin 1s linear infinite;
	}
	
	@keyframes spin {
		to { transform: rotate(360deg); }
	}
	
	.loading-tip text {
		font-size: 28rpx;
		color: #666;
	}
	
	/* 底部输入栏 */
	.bottombar {
		display: flex;
		align-items: center;
		padding: 16rpx 20rpx;
		background-color: #fff;
		border-top: 1px solid #eee;
	}
	
	.input-container {
		flex: 1;
		display: flex;
		align-items: center;
		gap: 16rpx;
		background-color: #f5f5f5;
		border-radius: 40rpx;
		padding: 14rpx 24rpx;
	}
	
	.camera-icon {
		width: 36rpx;
		height: 36rpx;
		color: #666;
	}
	
	.chat-input {
		flex: 1;
		font-size: 28rpx;
		min-height: 36rpx;
		line-height: 1.5;
		padding: 0;
		margin: 0;
		background-color: transparent;
	}
	
	.send-btn {
		width: 110rpx;
		height: 68rpx;
		background-color: #52c41a;
		color: #fff;
		border-radius: 34rpx;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 28rpx;
		font-weight: 500;
		margin-left: 16rpx;
		transition: background-color 0.2s;
	}
	
	.send-btn:active {
		background-color: #4aae17;
	}
	
	/* 历史对话面板 */
	.modal-mask {
		position: fixed;
		top: 0;
		left: 0;
		right: 0;
		bottom: 0;
		background-color: rgba(0, 0, 0, 0.5);
		z-index: 999;
		display: flex;
		justify-content: flex-start;
		animation: fadeIn 0.3s;
	}
	
	@keyframes fadeIn {
		from { opacity: 0; }
		to { opacity: 1; }
	}
	
	.history-panel {
		width: 600rpx;
		height: 100vh;
		background-color: #fff;
		box-shadow: 2rpx 0 10rpx rgba(0, 0, 0, 0.1);
		display: flex;
		flex-direction: column;
		transform: translateX(0);
		animation: slideIn 0.3s;
	}
	
	@keyframes slideIn {
		from { transform: translateX(-100%); }
		to { transform: translateX(0); }
	}
	
	.panel-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		height: 90rpx;
		padding: 0 30rpx;
		border-bottom: 1px solid #eee;
	}
	
	.panel-title {
		font-size: 32rpx;
		font-weight: 500;
		color: #333;
	}
	
	.panel-close {
		width: 36rpx;
		height: 36rpx;
	}
	
	.panel-content {
		flex: 1;
		overflow-y: auto;
		padding: 20rpx;
	}
	
	.history-item {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 24rpx 20rpx;
		border-radius: 12rpx;
		background-color: #f9f9f9;
		margin-bottom: 16rpx;
		transition: background-color 0.2s;
	}
	
	.history-item:active {
		background-color: #f0f0f0;
	}
	
	.history-title {
		font-size: 28rpx;
		color: #333;
		flex: 1;
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
		margin-right: 20rpx;
	}
	
	.arrow-icon {
		width: 28rpx;
		height: 28rpx;
		color: #999;
	}
	
	.no-history {
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		height: 300rpx;
		gap: 20rpx;
	}
	
	.no-history-img {
		width: 120rpx;
		height: 120rpx;
		opacity: 0.5;
	}
	
	.no-history text {
		font-size: 28rpx;
		color: #999;
	}
</style>
