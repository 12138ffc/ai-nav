"""激活千牛窗口并截图"""
import pyautogui
import subprocess
import time
import os

# 保存目录
out_dir = os.path.join(os.path.dirname(__file__), 'runtime', 'screenshots')
os.makedirs(out_dir, exist_ok=True)

# 用 PowerShell 激活千牛窗口
ps_script = '''
$h = (Get-Process AliWorkbench | Where-Object {$_.MainWindowTitle -match "聚游"}).MainWindowHandle
if ($h) {
    Add-Type @"
        using System;
        using System.Runtime.InteropServices;
        public class Win32 {
            [DllImport("user32.dll")]
            public static extern bool SetForegroundWindow(IntPtr hWnd);
            [DllImport("user32.dll")]
            public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
        }
"@
    [Win32]::ShowWindow($h, 9)  # SW_RESTORE
    [Win32]::SetForegroundWindow($h)
    Write-Output "OK:$h"
} else { Write-Output "NOT_FOUND" }
'''
result = subprocess.run(['powershell', '-Command', ps_script], capture_output=True, text=True, encoding='gbk')
print(result.stdout.strip())
time.sleep(2)

# 全屏截图
screenshot = pyautogui.screenshot()
path = os.path.join(out_dir, 'qianniu_main.png')
screenshot.save(path)
print(f"截图保存: {path} ({screenshot.width}x{screenshot.height})")
