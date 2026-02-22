# 健康提醒助手

完全免费，无需注册小程序。微信推送 + 网页App 组合方案。

## 快速开始

### 第一步：获取 Server酱 SendKey
1. 打开 https://sctapi.ftqq.com 用微信扫码登录
2. 登录后复制你的 **SendKey**
3. 打开 `config.json`，把 SendKey 填进去

### 第二步：安装 Python

Windows 默认没有安装 Python，需要手动安装：

1. 打开浏览器访问 https://www.python.org/downloads/
2. 点击 "Download Python 3.x.x" 下载安装包
3. 运行安装包，**务必勾选 "Add Python to PATH"**，再点击 Install Now
4. 安装完成后打开命令提示符（Win+R 输入 cmd），输入 `python --version` 确认安装成功

### 第三步：安装 Python 依赖
```
pip install requests schedule
```

### 第三步：启动
双击 `start.bat` 即可，会同时启动：
- 提醒脚本（后台推送微信通知）
- 网页服务器（供手机访问）

### 第四步：手机安装网页App
1. 查看 `start.bat` 启动后显示的电脑IP地址
2. 手机和电脑连同一个WiFi
3. 手机浏览器打开 `http://电脑IP:8080`
4. 浏览器菜单 → "添加到主屏幕" → 安装完成

---

## 提醒时间配置（config.json）

```json
{
  "send_key": "你的SendKey",
  "reminders": {
    "breakfast": "07:30",
    "lunch": "12:00",
    "dinner": "18:30",
    "exercise": { "start": "08:00", "end": "22:00" },
    "reflection": ["10:00", "14:00", "20:00"],
    "leetcode": { "start": "07:00", "end": "22:00" }
  }
}
```

修改后重启脚本即可生效。

---

## 提醒类型
| 类型 | 频率 | 默认时间 |
|------|------|---------|
| 早餐提醒 | 每天1次 | 07:30 |
| 午餐提醒 | 每天1次 | 12:00 |
| 晚餐提醒 | 每天1次 | 18:30 |
| 运动提醒 | 每小时整点 | 08:00-22:00 |
| 自我反省 | 每天3次 | 10:00 / 14:00 / 20:00 |
| 刷题提醒 | 每小时整点 | 07:00-22:00 |

---

## 注意事项
- 电脑需保持开机，提醒脚本才能运行
- 手机访问网页需和电脑在同一WiFi下
- 数据存储在手机浏览器本地，清除浏览器数据会丢失记录
