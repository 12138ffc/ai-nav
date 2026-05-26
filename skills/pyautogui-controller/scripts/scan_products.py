"""全屏截取千牛，找编辑按钮精确坐标"""
import pyautogui, subprocess, time, os

out = r'C:\Users\15978\.openclaw\workspace\skills\pyautogui-controller\scripts\runtime\screenshots'
os.makedirs(out, exist_ok=True)

# 激活并最大化
ps = r'''
$h = (Get-Process AliWorkbench | Where-Object {$_.MainWindowTitle -match "聚游"}).MainWindowHandle
Add-Type @"
    using System; using System.Runtime.InteropServices;
    public class W { [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n); [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r); }
    public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
"@
$r = New-Object RECT
[W]::GetWindowRect($h, [ref]$r)
Write-Output "$($r.Left),$($r.Top),$($r.Right),$($r.Bottom)"
[W]::ShowWindow($h, 3)
[W]::SetForegroundWindow($h)
'''
result = subprocess.run(['powershell', '-Command', ps], capture_output=True, text=True, encoding='utf-8')
print("窗口信息:", result.stdout.strip())
time.sleep(1.5)

# 全屏截图
s = pyautogui.screenshot()
s.save(os.path.join(out, 'fullscreen_now.png'))
print(f"全屏截图: {s.size}")
