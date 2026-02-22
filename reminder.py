import json
import time
import requests
from datetime import datetime

CONFIG_FILE = 'config.json'

def load_config():
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def send_wechat(send_key, title, content=''):
    url = f'https://sctapi.ftqq.com/{send_key}.send'
    try:
        r = requests.post(url, data={'title': title, 'desp': content}, timeout=10)
        result = r.json()
        if result.get('code') == 0:
            print(f'[{datetime.now().strftime("%H:%M:%S")}] 已发送: {title}')
        else:
            print(f'[{datetime.now().strftime("%H:%M:%S")}] 发送失败: {result}')
    except Exception as e:
        print(f'[{datetime.now().strftime("%H:%M:%S")}] 请求异常: {e}')

def in_range(start_str, end_str, hour):
    sh = int(start_str.split(':')[0])
    eh = int(end_str.split(':')[0])
    return sh <= hour <= eh

def check():
    config = load_config()
    key = config['send_key']
    r = config['reminders']
    now = datetime.now()
    hhmm = now.strftime('%H:%M')
    hh = now.hour
    mm = now.minute

    # 三餐提醒
    if hhmm == r['breakfast']:
        send_wechat(key, '🌅 早餐提醒', '该吃早饭了，记得打开App记录今天的早餐！')
    if hhmm == r['lunch']:
        send_wechat(key, '☀️ 午餐提醒', '午饭时间到，记得打开App记录今天的午餐！')
    if hhmm == r['dinner']:
        send_wechat(key, '🌙 晚餐提醒', '晚饭时间到，记得打开App记录今天的晚餐！')

    # 自我反省提醒
    for t in r['reflection']:
        if hhmm == t:
            send_wechat(key, '🪞 自我反省时间', '停下来想一想：今天的时间都花在哪了？有没有在做重要的事？')

    # 运动提醒（整点）
    if mm == 0 and in_range(r['exercise']['start'], r['exercise']['end'], hh):
        send_wechat(key, '🏃 运动提醒', '起来活动10分钟！久坐伤身，动一动保持状态。')

    # 刷题提醒（整点）
    if mm == 0 and in_range(r['leetcode']['start'], r['leetcode']['end'], hh):
        send_wechat(key, '💻 刷题提醒', '该刷题了！保持手感，每天进步一点点。')

def main():
    print('健康提醒助手已启动，按 Ctrl+C 退出')
    print(f'当前时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    print('---')

    # 启动时发一条测试消息
    config = load_config()
    if config['send_key'] != '在这里填入你的Server酱SendKey':
        send_wechat(config['send_key'], '✅ 健康提醒助手已启动', '提醒脚本运行正常，将按时推送各类提醒。')

    while True:
        try:
            check()
        except Exception as e:
            print(f'检查异常: {e}')
        time.sleep(60)  # 每分钟检查一次

if __name__ == '__main__':
    main()
