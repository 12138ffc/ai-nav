# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import mss

with mss.mss() as sct:
    screenshot = sct.grab(sct.monitors[1])
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_full2.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("full screenshot saved")
