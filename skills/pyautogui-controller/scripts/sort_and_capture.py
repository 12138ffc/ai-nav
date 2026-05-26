"""按累计销量排序并获取千牛商品列表"""
import pyautogui
import subprocess
import time
import os

out_dir = r'C:\Users\15978\.openclaw\workspace\skills\pyautogui-controller\scripts\runtime\screenshots'
os.makedirs(out_dir, exist_ok=True)

# 1. 激活千牛窗口
ps = '''
$h = (Get-Process AliWorkbench | Where-Object {$_.MainWindowTitle -match "聚游"}).MainWindowHandle
Add-Type @"
    using System; using System.Runtime.InteropServices;
    public class W32 {
        [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
        [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    }
"@
[W32]::ShowWindow($h, 1); [W32]::SetForegroundWindow($h); Write-Output "OK"
'''
subprocess.run(['powershell', '-Command', ps], capture_output=True, text=True, encoding='gbk')
time.sleep(1)

# 2. 移动到"出售中"标签并点击 - 只看出售中的商品
# 根据截图坐标，出售中按钮在 (220, 100) 附近
pyautogui.click(220, 100)
time.sleep(1.5)

# 3. 点击"累计销量"列头进行排序
# 表头在 (550, 205) 附近 - 累计销量列头
pyautogui.click(550, 205)
time.sleep(2)

# 4. 截图排序后的商品列表
screenshot = pyautogui.screenshot()
path = os.path.join(out_dir, 'qianniu_sorted.png')
screenshot.save(path)
print(f"✅ 排序完成，截图保存: {path}")

# 5. 再截一张局部（商品信息区域）
region = (200, 100, 900, 600)  # x, y, width, height
screenshot2 = pyautogui.screenshot(region=region)
path2 = os.path.join(out_dir, 'qianniu_list.png')
screenshot2.save(path2)
print(f"✅ 商品列表截图: {path2}")
