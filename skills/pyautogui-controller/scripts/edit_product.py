"""进入卡卡颂3.0的编辑页面，截图当前商品图片"""
import pyautogui
import subprocess
import time
import os

out_dir = r'C:\Users\15978\.openclaw\workspace\skills\pyautogui-controller\scripts\runtime\screenshots'
os.makedirs(out_dir, exist_ok=True)

# 激活千牛
ps = '''
$h = (Get-Process AliWorkbench | Where-Object {$_.MainWindowTitle -match "聚游"}).MainWindowHandle
Add-Type @"
    using System; using System.Runtime.InteropServices;
    public class W32 {
        [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
        [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    }
"@
[W32]::ShowWindow($h, 3); [W32]::SetForegroundWindow($h); Write-Output "OK"
'''
subprocess.run(['powershell', '-Command', ps], capture_output=True, text=True, encoding='gbk')
time.sleep(1.5)

# 点击第一条商品的"编辑商品"按钮
# 第一个商品的编辑按钮大约在 (1020, 270)
pyautogui.click(1020, 270)
time.sleep(3)

# 截图编辑页面
screenshot = pyautogui.screenshot()
path = os.path.join(out_dir, 'product_edit.png')
screenshot.save(path)
print(f"✅ 编辑页面截图: {path}")
