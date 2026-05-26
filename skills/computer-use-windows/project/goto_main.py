# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import pyautogui
import time
import win32gui, win32con

hwnd = 328222
rect = (1210, 191, 1765, 839)
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
time.sleep(0.5)

# The window has a left sidebar with icons.
# The first icon (at top) is likely "Chats/聊天" button.
# Sidebar starts at left edge of window: x=1210, width about 50-70px
# First icon is near the top: about y=240-260
print("Clicking left sidebar first icon to go to chat list...")
pyautogui.click(1235, 250)
time.sleep(0.5)

# Escape any sub-windows
for i in range(3):
    pyautogui.press('escape')
    time.sleep(0.2)

import mss
with mss.mss() as sct:
    screenshot = sct.grab(sct.monitors[1])
    output = r'C:\Users\15978\.openclaw\workspace\screenshot5.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("done")
