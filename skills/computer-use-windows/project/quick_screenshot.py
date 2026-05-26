import mss

with mss.mss() as sct:
    monitor = sct.monitors[1]
    output = r'C:\Users\15978\.openclaw\workspace\screenshot1.png'
    screenshot = sct.grab(monitor)
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print(f"saved to {output}")
