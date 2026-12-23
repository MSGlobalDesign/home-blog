"""Pin maker v3 (24 Dec 2026). The owner wants NO WORDS on pin images: this saves the photo alone.
python3 pins/make_pin.py PHOTO OUT.jpg
Extra arguments from the old version (headline, benefit line, colour) are accepted and ignored.
Ask Gemini for a VERTICAL 2:3 photo. It becomes 1000x1500. A square photo stays square, so no product is cut off.
"""
import sys
from PIL import Image, ImageOps
def make(photo, out, *_ignored):
    p = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    r = p.width / p.height
    size = (1000, 1500) if r <= .72 else (1000, round(1000 / r))
    ImageOps.fit(p, size, Image.LANCZOS).save(out, quality=92)
    if _ignored: print("Note: words are not drawn on pins any more. Put them in the title and description.")
if __name__ == "__main__": make(*sys.argv[1:])
