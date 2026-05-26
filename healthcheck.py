# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import requests, json, socket, platform, psutil
import subprocess, win32api, win32file, win32com.client

print("=== 🦅 青玄自检报告 ===")
print()

# 1. Gateway
print("【1/6】Gateway 状态")
try:
    r = requests.get("http://127.0.0.1:18790/status", timeout=3)
    print(f"  ✅ Gateway 响应: {r.status_code}")
except Exception as e:
    print(f"  ❌ Gateway: {e}")

# 2. LLM
print()
print("【2/6】LLM 连接")
try:
    r = requests.post(
        "https://api.deepseek.com/v1/chat/completions",
        headers={"Authorization": "Bearer sk-451392ce50b34b65b942af7c80b1b322", "Content-Type": "application/json"},
        json={"model": "deepseek-chat", "messages": [{"role": "user", "content": "ping"}], "max_tokens": 2},
        timeout=5
    )
    print(f"  ✅ DeepSeek API: {r.status_code}")
except Exception as e:
    print(f"  ❌ DeepSeek: {e}")

# 3. Python + dependencies
print()
print("【3/6】Python 环境")
try:
    p = subprocess.run(["E:\\视频\\ComfyUI-aki-v1.6\\python\\python.exe", "-c", 
        "import pyautogui,mss,psutil,pywin32; print('pyautogui,mss,psutil,pywin32 ✅')"],
        capture_output=True, text=True, timeout=10)
    print(f"  ✅ ComfyUI Python 3.11: {p.stdout.strip()}")
    if p.stderr: print(f"  ⚠️  {p.stderr[:200]}")
except Exception as e:
    print(f"  ❌ Python: {e}")

# 4. C盘
print()
print("【4/6】磁盘空间")
for d in ['C:', 'E:']:
    try:
        free = psutil.disk_usage(f"{d}\\").free
        gb = free / 1024**3
        flag = "⚠️" if gb < 5 else "✅"
        print(f"  {flag} {d}盘: {gb:.1f}GB 可用")
    except:
        print(f"  ❌ {d}盘: 读取失败")

# 5. 微信
print()
print("【5/6】微信进程")
wechat_procs = [p for p in psutil.process_iter(['name']) if 'WeChat' in p.info['name'] or 'WeChatAppEx' in p.info['name']]
if wechat_procs:
    print(f"  ✅ 微信运行中 ({len(wechat_procs)}个进程)")
else:
    print(f"  ❌ 微信未运行")

# 6. Edge 窗口
print()
print("【6/6】窗口状态")
import win32gui
def enum_handler(hwnd, wins):
    if win32gui.IsWindowVisible(hwnd):
        t = win32gui.GetWindowText(hwnd)
        r = win32gui.GetWindowRect(hwnd)
        if t.strip() and (r[2]-r[0]) > 100:
            wins.append((t[:50], r))
wins = []
win32gui.EnumWindows(enum_handler, wins)
for t, r in wins[-6:]:
    sz = f"{r[2]-r[0]}x{r[3]-r[1]}"
    print(f"  📄 {t} ({r[0]},{r[1]}) {sz}")

print()
print("=== 🏁 自检完成 ===")
