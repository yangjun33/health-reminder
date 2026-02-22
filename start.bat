@echo off
chcp 65001 >nul
echo 正在启动健康提醒助手...
cd /d "%~dp0"

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 未检测到Python，请先安装Python 3.x
    pause
    exit
)

REM 安装依赖
echo 正在检查依赖...
pip install requests schedule -q

REM 启动提醒脚本（后台）
start "健康提醒" python reminder.py

REM 启动Web服务器
echo 正在启动网页服务...
echo 手机访问: 请查看下方IP地址
ipconfig | findstr "IPv4"
echo 手机浏览器打开: http://上方IP地址:8080
python -m http.server 8080 --directory web
