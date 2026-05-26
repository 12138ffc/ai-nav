# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import mss
import time

time.sleep(0.3)

with mss.mss() as sct:
    # WeChat window at (1210, 191) 555x648
    region = {"left": 1210, "top": 191, "width": 555, "height": 648}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_wechat2.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print("wechat screenshot saved")
