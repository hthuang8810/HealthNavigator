<script>
export default {
  onLaunch() {
    console.log('App Launch')
  },
  onShow() {
    console.log('App Show')
  },
  onHide() {
    console.log('App Hide')
  }
}
</script>

<style>
:root {
  --bg-base: #f4f7f6;
  --bg-elevated: rgba(255, 255, 255, 0.82);
  --bg-strong: #ffffff;
  --bg-muted: #e7efed;
  --text-primary: #10231d;
  --text-secondary: #48605a;
  --text-tertiary: #708680;
  --brand-primary: #0f766e;
  --brand-secondary: #63c7bc;
  --brand-accent: #d6efe9;
  --brand-warm: #f6efe6;
  --brand-line: rgba(15, 118, 110, 0.12);
  --shadow-soft: 0 24rpx 60rpx rgba(16, 35, 29, 0.08);
  --shadow-card: 0 16rpx 40rpx rgba(19, 42, 35, 0.06);
  --radius-xl: 32rpx;
  --radius-lg: 24rpx;
  --radius-md: 18rpx;
  --safe-side: 24rpx;
  --page-gap: 22rpx;
}

page {
  background:
    radial-gradient(circle at top, rgba(214, 239, 233, 0.9), rgba(244, 247, 246, 0) 34%),
    linear-gradient(180deg, #f8fbfa 0%, #f4f7f6 100%);
  color: var(--text-primary);
  font-family: "SF Pro Display", "SF Pro Text", "PingFang SC", "Helvetica Neue", sans-serif;
}

view,
text,
button,
input,
scroll-view,
image,
video {
  box-sizing: border-box;
}

button {
  border: none;
}

button::after {
  border: none;
}

.app-shell {
  min-height: 100vh;
  padding: 0 var(--safe-side) 40rpx;
}

.top-safe {
  padding-top: calc(var(--status-bar-height) + 24rpx);
}

.glass-card {
  background: var(--bg-elevated);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.7);
  box-shadow: var(--shadow-soft);
}

.solid-card {
  background: var(--bg-strong);
  box-shadow: var(--shadow-card);
}

.section-title-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  margin-bottom: 22rpx;
}

.section-eyebrow {
  font-size: 22rpx;
  letter-spacing: 3rpx;
  text-transform: uppercase;
  color: var(--brand-primary);
}

.section-title {
  font-size: 38rpx;
  line-height: 1.2;
  font-weight: 600;
  color: var(--text-primary);
}

.section-desc {
  font-size: 26rpx;
  line-height: 1.6;
  color: var(--text-secondary);
}

.capsule {
  display: inline-flex;
  align-items: center;
  gap: 10rpx;
  padding: 12rpx 22rpx;
  border-radius: 999rpx;
  background: rgba(255, 255, 255, 0.72);
  color: var(--brand-primary);
  font-size: 22rpx;
  letter-spacing: 1rpx;
  border: 1px solid rgba(15, 118, 110, 0.08);
}

.primary-btn,
.secondary-btn {
  height: 80rpx;
  border-radius: 999rpx;
  padding: 0 28rpx;
  font-size: 26rpx;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.primary-btn {
  background: linear-gradient(135deg, var(--brand-primary), #155e75);
  color: #ffffff;
  box-shadow: 0 18rpx 36rpx rgba(15, 118, 110, 0.22);
}

.secondary-btn {
  background: rgba(255, 255, 255, 0.82);
  color: var(--text-primary);
  border: 1px solid rgba(16, 35, 29, 0.08);
}

.page-panel {
  border-radius: var(--radius-xl);
  padding: 28rpx;
  margin-bottom: var(--page-gap);
}

.subtle-text {
  color: var(--text-tertiary);
  font-size: 24rpx;
}
</style>
