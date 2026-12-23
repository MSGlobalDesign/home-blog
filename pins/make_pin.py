"""Pin template v2 (Dec 2026). One bright photo, big keyword headline, one benefit line.
python3 pins/make_pin.py PHOTO OUT.jpg "Headline of 2 to 6 words" "Short benefit line" [green|clay|navy|cream]
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "template")
C = {"green": ("#1F4D3A", "#FFFFFF", "#FFD98A"), "clay": ("#B4492B", "#FFFFFF", "#FFE9C9"),
     "navy": ("#1E2F55", "#FFFFFF", "#FFD98A"), "cream": ("#FFF6E6", "#1C1C1C", "#A63D1E")}
W, H, M = 1000, 1500, 60
def font(n, s): return ImageFont.truetype(os.path.join(D, n), s)
def wrap(d, t, f, w):
    out, cur = [], ""
    for x in t.split():
        n = (cur + " " + x).strip()
        if d.textlength(n, font=f) <= w or not cur: cur = n
        else: out.append(cur); cur = x
    return out + [cur]
def make(photo, out, head, sub, col="green"):
    bg, fg, ac = C[col]; im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    if len(head.split()) > 7: sys.exit("Headline too long: use 2 to 6 words")
    for s in range(136, 60, -4):
        f = font("Poppins-Bold.ttf", s); L = wrap(d, head, f, W - 2*M)
        if len(L) <= 2 and all(d.textlength(x, font=f) <= W - 2*M for x in L): break
    y = 56
    for x in L: d.text((W/2, y), x, font=f, fill=fg, anchor="ma"); y += int(s*1.1)
    fs = 46
    while d.textlength(sub, font=font("Poppins-Medium.ttf", fs)) > W - 2*M: fs -= 2
    y += 22; d.text((W/2, y), sub, font=font("Poppins-Medium.ttf", fs), fill=ac, anchor="ma"); y += fs + 46
    p = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    p = ImageEnhance.Color(ImageEnhance.Brightness(p).enhance(1.08)).enhance(1.08)
    # Never hide part of the product: if filling the space would cut more than 8% of the photo,
    # show the whole photo in the middle over a soft blurred copy of itself.
    w, h = W, H - y; k = max(w/p.width, h/p.height); cut = 1 - (w*h)/(p.width*k*p.height*k)
    if cut <= .08: im.paste(ImageOps.fit(p, (w, h), Image.LANCZOS), (0, y))
    else:
        im.paste(ImageOps.fit(p, (w//8, h//8)).filter(ImageFilter.GaussianBlur(9)).resize((w, h), Image.BICUBIC), (0, y))
        q = ImageOps.contain(p, (w, h), Image.LANCZOS); im.paste(q, ((w - q.width)//2, y + (h - q.height)//2))
        print("Note: whole photo kept with soft sides. Use a SQUARE photo to fill the pin.")
    im.save(out, quality=90)
if __name__ == "__main__": make(*sys.argv[1:])
