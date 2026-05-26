"""最大化千牛窗口并滚动获取完整商品列表"""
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
        [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    }
    public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
"@
[W32]::ShowWindow($h, 3)  # SW_MAXIMIZE
[W32]::SetForegroundWindow($h)
Write-Output "OK"
'''
subprocess.run(['powershell', '-Command', ps], capture_output=True, text=True, encoding='gbk')
time.sleep(1.5)

# 截图最大化后的全屏
screenshot = pyautogui.screenshot()
path = os.path.join(out_dir, 'qianniu_max.png')
screenshot.save(path)
print(f"✅ 最大化截图: {path}")

# 滚动到底部查看更多商品
for i in range(3):
    pyautogui.scroll(-300)  # 向下滚
    time.sleep(0.5)

time.sleep(1)
screenshot2 = pyautogui.screenshot()
path2 = os.path.join(out_dir, 'qianniu_scrolled.png')
screenshot2.save(path2)
print(f"✅ 滚动后截图: {path2}")

# 滚回顶部
pyautogui.scroll(1000)
time.sleep(1)
