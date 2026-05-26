# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import win32gui, win32con

hwnd = 328222

# Check window state
placement = win32gui.GetWindowPlacement(hwnd)
print(f"Window placement: {placement}")
show_cmd = placement[3]
states = {1:'SW_SHOWNORMAL', 2:'SW_SHOWMINIMIZED', 3:'SW_SHOWMAXIMIZED'}
print(f"Show state: {show_cmd} ({states.get(show_cmd, 'UNKNOWN')})")

rect = win32gui.GetWindowRect(hwnd)
print(f"Window rect: {rect}")

# Check if window is really visible
is_visible = win32gui.IsWindowVisible(hwnd)
print(f"Is visible: {is_visible}")

# Check iconified/minimized state
is_iconic = win32gui.IsIconic(hwnd)
print(f"Is iconic (minimized): {is_iconic}")

# Try to restore and bring to front
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
print(f"After restore - foreground HWND: {win32gui.GetForegroundWindow()}")

rect2 = win32gui.GetWindowRect(hwnd)
print(f"Window rect after restore: {rect2}")

# List all visible windows again to check Z-order
def enum_top(hwnd, lParam):
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        w = win32gui.GetWindowRect(hwnd)[2] - win32gui.GetWindowRect(hwnd)[0]
        if title.strip() and w > 50:
            print(f"  Z-Order: HWND={hwnd} title='{title}' rect={win32gui.GetWindowRect(hwnd)}")
    return True

print("\n=== Windows Z-order (top to bottom) ===")
win32gui.EnumWindows(enum_top, None)
