"""Wordless Etsy pins (25 Dec 2026). Owner's rule of 24 Dec: no added words on pin images.
Cuts the two real printed pages out of each listing's main photo ("listing/<key> 1.jpg") and lays them on a desk.
No headline, label or strip. The words go in the pin title and description.   python3 build_wordless_pins.py OUT_DIR [key ...]
"""
import sys, os, base64, io
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
C = {'numsearch': ('#e3e1f0','#34398b','#e8783a'), 'ws2': ('#d9e3e6','#23414f','#c9673f'), 'dot': ('#fbe5d0','#1f6fb8','#ef6a4a'),
     'plants': ('#dde8d8','#1f5a3d','#d9734a'), 'meal': ('#f0e2cf','#8a3324','#d99a2b'), 'declutter': ('#efe3d2','#1f4e63','#e0893e'),
     'peri': ('#f3e4da','#3f6f60','#d9735a'), 'hotflash': ('#dfe9e3','#3f6f60','#d9735a'), 'hrt': ('#efe2dc','#3f6f60','#cf6a52'),
     'work': ('#e4e6dc','#3f6f60','#d9735a'), 'bundle': ('#f1e3d8','#3f6f60','#d9735a')}
def page(k, side):
    im = Image.open(f'{H}/listing/{k} 1.jpg').convert('RGB')
    x = 84 if side == 'l' else 1036
    p = im.crop((x + 1, 637, x + 879, 1773)); d = ImageDraw.Draw(p)
    d.rectangle((846, 40, 878, 1136) if side == 'l' else (0, 40, 32, 1136), fill='white')   # binder rings sat on the blank margin
    b = io.BytesIO(); p.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def sh(src, x, y, w, r, z): return f'<img src="{src}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z}">'
def pen(x, y, r, c): return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:9;filter:drop-shadow(5px 9px 6px rgba(40,25,10,.32))" width="430" height="35" viewBox="0 0 420 34"><rect x="46" y="5" width="350" height="24" rx="11" fill="{c}"/><rect x="60" y="9" width="320" height="5" rx="2.5" fill="#fff" opacity=".35"/><path d="M50 6 L8 17 L50 28Z" fill="#d9d4cb"/><path d="M16 15 L2 17 L16 19Z" fill="#333"/><rect x="300" y="0" width="92" height="7" rx="3" fill="#cfc9bd"/></svg>'
def clip(x, y, r): return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:9;filter:drop-shadow(2px 4px 3px rgba(40,25,10,.3))" width="46" height="110" viewBox="0 0 46 110"><path d="M12 30 V82 a11 11 0 0 0 22 0 V22 a15 15 0 0 0 -30 0 V84 a19 19 0 0 0 38 0 V34" fill="none" stroke="#8f979c" stroke-width="5" stroke-linecap="round"/></svg>'
def doc(k):
    bg, ink, ac = C[k]
    if k == 'bundle':
        ps = [page('peri','l'), page('hotflash','r'), page('hrt','l'), page('work','r')]
        b = ''.join(sh(p, [28, 512][i % 2], [92, 770][i // 2], 460, [-1.6, 1.4, 1.2, -1.3][i], 3 + i) for i, p in enumerate(ps))
    else:
        b = sh(page(k,'r'), 318, 46, 640, 4, 2) + sh(page(k,'l'), 44, 598, 660, -3, 4) + pen(655, 1270, -58, ac) + clip(600, 538, 6)
    band = f'<div style="position:absolute;left:-200px;top:520px;width:1500px;height:520px;background:{ink};transform:rotate(-24deg);opacity:.92"></div>'
    return f'<meta charset=utf8><style>*{{margin:0}}body{{width:1000px;height:1500px;overflow:hidden;position:relative;background:{bg}}}img{{position:absolute;background:#fff;box-shadow:0 3px 5px rgba(50,30,10,.2),0 18px 34px rgba(50,30,10,.34)}}</style>{band}{b}'
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); g = br.new_page(viewport={'width': 1000, 'height': 1500})
        for k in sys.argv[2:] or list(C):
            g.set_content(doc(k)); g.wait_for_timeout(200); g.screenshot(path=f'{out}/{k}.jpg', type='jpeg', quality=91)
