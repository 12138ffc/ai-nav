# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con
import time
import pyautogui
import mss

wechat_hwnd = 328222
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.3)

# Focus top of chat list then press down arrow repeatedly to highlight "彪砸"
# Click somewhere in the chat list area to get focus
pyautogui.click(350, 180)
time.sleep(0.3)

# Press down many times to scroll through list
for i in range(10):
    pyautogui.press('down')
    time.sleep(0.1)

time.sleep(0.3)

# Now take a full-res screenshot of the entire screen
with mss.mss() as sct:
    screenshot = sct.grab(sct.monitors[1])
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_highres.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("high res screenshot saved")
