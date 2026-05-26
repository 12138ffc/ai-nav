# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con, win32api
import time
import pyautogui

# Make sure WeChat is foreground
wechat_hwnd = 328222
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.3)

# Press Ctrl+F to focus search
pyautogui.hotkey('ctrl', 'f')
time.sleep(0.5)

# Type the Chinese characters for "彪砸" using clipboard
# Copy the characters to clipboard first
import subprocess
subprocess.run(['cmd', '/c', 'echo|set /p="彪砸"|clip'], shell=True)
time.sleep(0.3)

# Paste
pyautogui.hotkey('ctrl', 'v')
time.sleep(1)

# Press Enter to search
pyautogui.press('enter')
time.sleep(0.5)

import mss
with mss.mss() as sct:
    screenshot = sct.grab(sct.monitors[1])
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_search2.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("done")
