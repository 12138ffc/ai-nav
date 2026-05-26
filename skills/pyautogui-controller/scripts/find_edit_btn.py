"""找到编辑按钮并尝试点击"""
import pyautogui
import subprocess
import time
import os

out_dir = r'C:\Users\15978\.openclaw\workspace\skills\pyautogui-controller\scripts\runtime\screenshots'
os.makedirs(out_dir, exist_ok=True)

# 调用写好的激活脚本
subprocess.run(['powershell', '-File', r'C:\Users\15978\.openclaw\workspace\skills\pyautogui-controller\scripts\activate_qianniu.ps1'], capture_output=True)
time.sleep(1.5)

# 截取屏幕中间的编辑按钮区域
region = (880, 235, 200, 100)
s = pyautogui.screenshot(region=region)
s.save(os.path.join(out_dir, 'edit_btn_area.png'))
print(f"编辑区域截图: {s.size}")

# 尝试在多个可能的y坐标点击"编辑商品"
for y_offset in [0, 25, 50, 75]:
    y = 235 + y_offset
    pyautogui.moveTo(950, y, duration=0.3)
    time.sleep(0.3)
    # 每次尝试截图
    s2 = pyautogui.screenshot(region=(880, 220, 200, 100))
    s2.save(os.path.join(out_dir, f'hover_y{y}.png'))
    
print("尝试了多个位置，请检查截图")
