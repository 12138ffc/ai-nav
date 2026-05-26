# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import platform, subprocess, re, psutil, winreg

print("=== 硬件配置 ===")

# CPU
print(f"\nCPU: {platform.processor()}")
try:
    c = subprocess.run("wmic cpu get name", capture_output=True, text=True, shell=True)
    for line in c.stdout.splitlines():
        if line.strip() and 'Name' not in line:
            print(f"  Model: {line.strip()}")
except: pass

# RAM
mem = psutil.virtual_memory()
print(f"\n内存: {mem.total / 1024**3:.1f} GB")

# GPU
try:
    g = subprocess.run("wmic path win32_VideoController get name,AdapterRAM", capture_output=True, text=True, shell=True)
    for line in g.stdout.splitlines():
        if line.strip() and 'Name' not in line and 'AdapterRAM' not in line:
            parts = line.split()
            if parts:
                ram_bytes = None
                if len(parts) > 1 and parts[-1].isdigit():
                    ram_bytes = int(parts[-1])
                    name = ' '.join(parts[:-1])
                else:
                    name = ' '.join(parts)
                if ram_bytes:
                    print(f"\nGPU: {name} ({ram_bytes/1024**3:.1f} GB VRAM)")
                else:
                    print(f"\nGPU: {name}")
except: pass

# Disk
for d in ['C:', 'E:']:
    try:
        u = psutil.disk_usage(f"{d}\\")
        print(f"\n{d}盘: {u.total/1024**3:.1f}GB 总, {u.free/1024**3:.1f}GB 空闲")
    except: pass

# OS
print(f"\n系统: {platform.platform()}")
print(f"版本: Windows {platform.version()}")

# RDR2 requirements for reference
print()
print("=== 荒野大镖客2 最低配置 ===")
print("CPU: Intel Core i5-2500K / AMD FX-6300")
print("RAM: 8 GB")
print("GPU: NVIDIA GTX 770 2GB / AMD Radeon R9 280 3GB")
print("磁盘: 150 GB")
print()
print("=== 推荐配置 ===")
print("CPU: Intel Core i7-4770K / AMD Ryzen 5 1500X")
print("RAM: 12 GB")
print("GPU: NVIDIA GTX 1060 6GB / AMD RX 480 4GB")
