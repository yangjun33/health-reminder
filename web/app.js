// 存储工具
const DB = {
  getRecords() {
    return JSON.parse(localStorage.getItem('records') || '[]')
  },
  saveRecord(record) {
    const records = this.getRecords()
    records.unshift({ ...record, id: Date.now(), time: new Date().toLocaleString('zh-CN') })
    localStorage.setItem('records', JSON.stringify(records))
  },
  getTodayRecords() {
    const today = new Date().toLocaleDateString('zh-CN')
    return this.getRecords().filter(r => r.time.startsWith(today))
  },
  getRecordsByDate(dateStr) {
    return this.getRecords().filter(r => r.time.startsWith(dateStr))
  }
}

const TYPE_LABEL = {
  breakfast: '🌅 早餐',
  lunch: '☀️ 午餐',
  dinner: '🌙 晚餐',
  exercise: '🏃 运动',
  reflection: '🪞 自我反省',
  leetcode: '💻 刷题'
}

// 注册 Service Worker
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/sw.js').catch(() => {})
}
