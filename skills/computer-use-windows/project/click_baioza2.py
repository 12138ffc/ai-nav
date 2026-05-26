import pyautogui
import time

# Use tab to move focus into chat list, then click on "彪砸"
import win32gui, win32con, win32api

# First bring all WeChatAppEx windows to front
# WeChat window at roughly (950, 120)
hwnd = 328222
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
time.sleep(0.5)

# Click on "彪砸" - roughly 3rd item from top
# Window starts at ~950, ~120. Chat list starts around y=170
# "彪砸" is 2nd visible item, around y=210-250
pyautogui.click(1010, 230)
time.sleep(1)

# Screenshot to verify
import mss
with mss.mss() as sct:
    region = {"left": 950, "top": 120, "width": 430, "height": 620}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_chat2.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("done")
