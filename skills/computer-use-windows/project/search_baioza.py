# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con
import time
import pyautogui

wechat_hwnd = 328222
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.5)

# Try clicking on the chat list area - first check what we're seeing
# The window was moved to (200, 100). Let's click in the left sidebar area
print("Clicking left sidebar to ensure on right page...")

# Left sidebar icons area: x ~ 205-240, y ~ 140-180 for first icon
pyautogui.click(220, 160)  # First icon (Chats)
time.sleep(0.5)

# Now click search box area (top of window)
# Search box roughly at x=250-400, y=120-150
pyautogui.click(320, 135)
time.sleep(0.3)

# Type "彪砸" to search
pyautogui.write('biaozha', interval=0.05)
time.sleep(0.3)
pyautogui.write('biaoza', interval=0.05)
time.sleep(0.3)

# Or try typing pinyin
pyautogui.press('backspace')
pyautogui.press('backspace')
pyautogui.press('backspace')
pyautogui.press('backspace')
pyautogui.press('backspace')
pyautogui.press('backspace')
time.sleep(0.2)
pyautogui.write('biao za', interval=0.05)
time.sleep(1)

import mss
with mss.mss() as sct:
    screenshot = sct.grab(sct.monitors[1])
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_search.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("search screenshot saved")
