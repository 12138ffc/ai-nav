import pyautogui
import time
import win32gui, win32con

# Bring WeChat to front
hwnd = 328222
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
time.sleep(0.3)

# Go to main chat list - hit escape a few times
pyautogui.press('escape')
time.sleep(0.3)
pyautogui.press('escape')
time.sleep(0.5)

# Click on the left sidebar search area to get focus, then use more precise approach

# From the full desktop screenshot, window is roughly at (950, 120), size ~430x640
# Chat list items start around y=170 
# "彪砸" is the 2nd chat item. With each item ~65px height, it's around y=235-300

# Let me try clicking more precisely on "彪砸" area
# The left side of chat list starts around x=970, "彪砸" name is at about x=1000-1080
pyautogui.click(1040, 260)
time.sleep(1)

# Screenshot full desktop to see result
import mss
with mss.mss() as sct:
    region = {"left": 0, "top": 0, "width": 1920, "height": 1080}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot3.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("full screenshot saved")
