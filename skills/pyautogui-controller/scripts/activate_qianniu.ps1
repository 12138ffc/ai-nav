Add-Type @"
    using System;
    using System.Runtime.InteropServices;
    public class W32 {
        [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
        [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    }
"@
$h = (Get-Process AliWorkbench | Where-Object {$_.MainWindowTitle -match "聚游"}).MainWindowHandle
[W32]::ShowWindow($h, 3)
[W32]::SetForegroundWindow($h)
Write-Output "OK"
