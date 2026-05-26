# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con

def enum_handler(hwnd, windows):
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        rect = win32gui.GetWindowRect(hwnd)
        w = rect[2] - rect[0]
        h = rect[3] - rect[1]
        if title.strip() and w > 100 and h > 100:
            windows.append((hwnd, repr(title), cls, rect, w, h))
    return True

windows = []
win32gui.EnumWindows(enum_handler, windows)

print("=== ALL VISIBLE WINDOWS (sorted by Z-order top to bottom) ===")
for hwnd, title, cls, rect, w, h in windows[-25:]:
    print(f"  HWND:{hwnd:8d} | {title:40s} | {cls:30s} | ({rect[0]},{rect[1]})-({rect[2]},{rect[3]}) {w}x{h}")
