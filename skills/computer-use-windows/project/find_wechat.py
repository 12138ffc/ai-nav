# Look up WeChat window using pywin32
import win32gui
import win32con
import time

def callback(hwnd, windows):
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        cls = win32gui.GetClassName(hwnd)
        if '微信' in title or 'WeChat' in title or 'Weixin' in title:
            windows.append((hwnd, title, cls))
    return True

windows = []
win32gui.EnumWindows(callback, windows)

for hwnd, title, cls in windows:
    print(f"HWND: {hwnd} | Title: {title} | Class: {cls}")

if windows:
    hwnd = windows[0][0]
    # Bring to foreground
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(1)
    
    rect = win32gui.GetWindowRect(hwnd)
    print(f"Position: left={rect[0]} top={rect[1]} right={rect[2]} bottom={rect[3]}")
    print(f"Size: {rect[2]-rect[0]}x{rect[3]-rect[1]}")
