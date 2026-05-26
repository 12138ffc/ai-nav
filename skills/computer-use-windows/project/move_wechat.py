# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con, win32api
import time
import pyautogui

# First, find ALL Edge windows and minimize them
def enum_handler(hwnd, windows):
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        if title and ('Edge' in title or 'edge' in title or 'OpenClaw' in title):
            windows.append((hwnd, title, cls))
    return True

all_windows = []
win32gui.EnumWindows(enum_handler, all_windows)
print("Edge/OpenClaw windows found:")
for hwnd, t, c in all_windows:
    print(f"  HWND:{hwnd} | {t} | {c}")

# Minimize all Edge windows
for hwnd, t, c in all_windows:
    win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)
    time.sleep(0.2)
    print(f"Minimized: {t}")

time.sleep(0.5)

# Now bring WeChat window to front  
wechat_hwnd = 328222
win32gui.ShowWindow(wechat_hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.5)

# Also move it to a clear position (left side of screen, away from where Edge was)
# Edge was fullscreen (-8,-8 to 1928,1088), so moving WeChat to top-left
win32gui.SetWindowPos(wechat_hwnd, 0, 200, 100, 555, 648, win32con.SWP_NOZORDER)
time.sleep(0.3)

rect = win32gui.GetWindowRect(wechat_hwnd)
print(f"WeChat now at: {rect}")
