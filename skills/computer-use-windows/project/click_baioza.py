import pyautogui
import time

# Bring WeChat to front first
import win32gui, win32con
hwnd = 328222
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
time.sleep(0.5)

# Click on "彪砸" chat item in the chat list
# Window at (1210, 191), "彪砸" is 2nd item ~(1230, 280)
pyautogui.click(1230, 280)
time.sleep(0.5)

# Now take a screenshot to verify we're in the chat
import mss
with mss.mss() as sct:
    region = {"left": 1210, "top": 191, "width": 555, "height": 648}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_chat.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("chat screenshot saved")
