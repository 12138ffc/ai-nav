# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con
import time
import pyautogui

wechat_hwnd = 328222
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.3)

# Click on the chat list area to give it focus
# Window at (200, 100, 755, 748). Chat list starts around x=220, y=160
pyautogui.click(400, 200)
time.sleep(0.3)

# Scroll down in chat list
pyautogui.scroll(-3)  # scroll down 3 notches
time.sleep(0.5)

import mss
with mss.mss() as sct:
    region = {"left": 200, "top": 100, "width": 555, "height": 648}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_wechat3.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("scrolled screenshot saved")
