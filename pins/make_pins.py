"""Build finished 1000x1500 pins (watermark cropped, cream headline banner) from Gemini downloads.
Usage: python3 pins/make_pins.py [ASIN ...]   (no args = every ASIN whose download exists)"""
import sys, os, textwrap
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from plan_20261223 import P
from PIL import Image, ImageDraw, ImageFont
D = "/mnt/user-data/uploads/Downloads/"
OUT = os.path.join(os.path.dirname(__file__), "queue")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; FS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
want = set(sys.argv[1:])
for p in P:
    asin, head, sub = p[1], p[3], p[4]
    if want and asin not in want: continue
    src = D + f"pin_20261223_{asin}.png"
    if not os.path.exists(src): continue
    im = Image.open(src).convert("RGB"); w, h = im.size
    # remove the Gemini sparkle watermark (bottom right, x .81-.89, y .87-.94) by inpainting it from its surroundings
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); m = np.zeros(a.shape[:2], np.uint8)
    m[int(h*.879):int(h*.928), int(w*.82):int(w*.89)] = 255
    a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA); im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
    im = im.crop((0, 0, w, h - int(h * 0.02))); w, h = im.size
    t = 2 / 3
    if w / h > t: nw = int(h * t); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
    else: nh = int(w / t); im = im.crop((0, h - nh, w, h))
    im = im.resize((1000, 1500), Image.LANCZOS)
    ov = Image.new("RGBA", (1000, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, 1000, 420], fill=(250, 246, 240, 235)); d.rectangle([0, 416, 1000, 424], fill=(181, 101, 29, 255))
    ft = ImageFont.truetype(FB, 86); fs = ImageFont.truetype(FS, 38)
    lines = textwrap.wrap(head, 18)[:3]; y = 60
    for l in lines:
        wd = d.textlength(l, font=ft); d.text(((1000 - wd) / 2, y), l, font=ft, fill=(40, 30, 25, 255)); y += 100
    wd = d.textlength(sub, font=fs); d.text(((1000 - wd) / 2, y + 20), sub, font=fs, fill=(110, 70, 30, 255))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    im.save(os.path.join(OUT, f"pin_{asin}.jpg"), quality=88)
    print("built", asin)
