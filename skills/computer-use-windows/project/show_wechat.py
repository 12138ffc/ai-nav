# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con
import time

# Minimize the Edge window that covers everything
edge_hwnd = 131144
print(f"Minimizing Edge window HWND={edge_hwnd}...")
win32gui.ShowWindow(edge_hwnd, win32con.SW_MINIMIZE)
time.sleep(0.5)

# Now bring WeChat to front
wechat_hwnd = 328222
print(f"Bringing WeChat HWND={wechat_hwnd} to front...")
win32gui.ShowWindow(wechat_hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(1)

rect = win32gui.GetWindowRect(wechat_hwnd)
print(f"WeChat window: {rect}")

# Verify foreground window
fg = win32gui.GetForegroundWindow()
fg_title = win32gui.GetWindowText(fg)
print(f"Foreground window: HWND={fg}, title='{fg_title}'")
