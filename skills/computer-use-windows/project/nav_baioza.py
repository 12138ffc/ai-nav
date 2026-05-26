import pyautogui
import time
import win32gui, win32con

# Bring WeChat to front
hwnd = 328222
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)
time.sleep(0.3)

# Need to go back to main chat list first. Press Escape to dismiss any search/selection
pyautogui.press('escape')
time.sleep(0.3)
pyautogui.press('escape')
time.sleep(0.5)

# Click at a known empty spot in chat list to ensure focus on chat list
# Chat list area roughly: left side of window, from ~970 to ~1130 horizontally, ~170 to ~700 vertically
# Click roughly middle of chat list
pyautogui.click(1050, 400)
time.sleep(0.3)

# Now use keyboard Down to navigate to "彪砸"
# "彪砸" is the 2nd item. Press Down once (current selection is 1st)
pyautogui.press('down')
time.sleep(0.3)
pyautogui.press('down')
time.sleep(0.3)
pyautogui.press('down')
time.sleep(0.3)

# Take screenshot to see what's selected now
import mss
with mss.mss() as sct:
    region = {"left": 950, "top": 120, "width": 430, "height": 620}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_nav.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("nav screenshot saved")
