# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import pyautogui
import time
import win32gui, win32con

# First list all visible windows to find all WeChat related windows
def enum_handler(hwnd, windows):
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        if '微信' in title or 'WeChat' in title or 'Weixin' in title or (title.strip() and 50 < rect[2]-rect[0] < 600):
            windows.append((hwnd, title, cls, rect))
    return True

windows = []
win32gui.EnumWindows(enum_handler, windows)
for hwnd, title, cls, rect in windows:
    print(f"HWND:{hwnd} | Title:{repr(title)} | Class:{cls} | Rect:{rect}")

# Find the WeChat window specifically
wechat_hwnd = None
for hwnd, title, cls, rect in windows:
    if '微信' in title:
        wechat_hwnd = hwnd
        break

if wechat_hwnd:
    print(f"\nFound WeChat: HWND={wechat_hwnd}")
    win32gui.ShowWindow(wechat_hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(wechat_hwnd)
    time.sleep(0.5)
    rect = win32gui.GetWindowRect(wechat_hwnd)
    print(f"Window rect after restore: {rect}")
    
    # Escape out of any sub-window
    for i in range(5):
        pyautogui.press('escape')
        time.sleep(0.2)
    time.sleep(0.5)
    
    # Take full screenshot
    import mss
    with mss.mss() as sct:
        screenshot = sct.grab(sct.monitors[1])
        output = r'C:\Users\15978\.openclaw\workspace\screenshot4.png'
        mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
        print(f"WeChat position: {rect}")
else:
    print("WeChat window not found!")
