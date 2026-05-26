import mss
import mss.tools

with mss.mss() as sct:
    # WeChat window: left=1210 top=191 right=1765 bottom=839
    region = {"left": 1210, "top": 191, "width": 555, "height": 648}
    screenshot = sct.grab(region)
    output = r'C:\Users\15978\.openclaw\workspace\screenshot_wechat.png'
    mss.tools.to_png(screenshot.rgb, screenshot.size, output=output)
    print(f"saved to {output}")
