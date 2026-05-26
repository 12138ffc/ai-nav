# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con
import time

# Minimize Edge
edge_hwnd = 131144
win32gui.ShowWindow(edge_hwnd, win32con.SW_MINIMIZE)
print(f"Edge minimized: {win32gui.IsIconic(edge_hwnd)}")
time.sleep(0.5)

# Bring WeChat to top
wechat_hwnd = 328222
win32gui.ShowWindow(wechat_hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(wechat_hwnd)
time.sleep(0.5)

# Confirm
fg = win32gui.GetForegroundWindow()
print(f"Foreground: HWND={fg}, title='{win32gui.GetWindowText(fg)}'")
print(f"WeChat rect: {win32gui.GetWindowRect(wechat_hwnd)}")
