import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from allcfg import T
from allphotos import dk,FOOT,SAMPLE
F='/home/claude/home-blog/pins/template/Poppins-'
W,H,FPS=1080,1350,30
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def font(b,n): return ImageFont.truetype(F+('Bold' if b else 'Medium')+'.ttf',n)
def ctext(d,y,t,f,c): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
def prep(path,ang):
    im=Image.open(path).convert('RGB').resize((700,906),Image.LANCZOS); pad=60
    s=Image.new('RGBA',(700+2*pad,906+2*pad),(50,30,10,0)); m=Image.new('L',s.size,0); ImageDraw.Draw(m).rectangle([pad,pad+14,pad+700,pad+920],fill=95); m=m.filter(ImageFilter.GaussianBlur(20)); s.putalpha(m)
    p=Image.new('RGBA',s.size,(0,0,0,0)); p.paste(im,(pad,pad)); s=Image.alpha_composite(s,p).rotate(ang,Image.BICUBIC,expand=True)
    return np.array(s)
def paste(dst,sp,x,y):
    h,w=sp.shape[:2]; x=int(round(x));y=int(round(y)); x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    s=sp[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:].astype(np.uint16); r=dst[y0:y1,x0:x1]
    r[:]=((s[...,:3].astype(np.uint16)*a+r.astype(np.uint16)*(255-a)+127)//255).astype(np.uint8)
def make(k):
    v=T[k]; bg,ink,ac=[hx(c) for c in v['col']]; ac=hx(dk(v['col'][2]))
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',f'vid/{k}.mp4'],stdin=subprocess.PIPE)
    put=lambda a,n=1:[p.stdin.write(a.tobytes()) for _ in range(n)]
    hero=np.array(Image.open(f'etsyout/{k} 1.jpg').convert('RGB').resize((W,H),Image.LANCZOS)); put(hero,int(1.9*FPS))
    st=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(st); f=70
    while d.textlength(v['head'],font=font(1,f))>1000: f-=2
    ctext(d,34,v['head'],font(1,f),ink); base=np.array(st)
    a=hero.astype(np.float32); 
    for i in range(8): put(cv2.addWeighted(hero,1-(i+1)/8,base,(i+1)/8,0))
    pages=v['vid']; hold=(14.2-1.9-.27-1.9-.27)/len(pages); 
    hold=min(hold,1.75); angs=[-1.2,1.0,-.6,1.3,-1,.7]
    for i,(n,l) in enumerate(pages):
        sp=prep(f'shp/{k}-{n}.png',angs[i%6]); ty=150+453-sp.shape[0]/2; tx=W/2-sp.shape[1]/2
        cap=Image.new('RGBA',(W,130),(0,0,0,0)); cd=ImageDraw.Draw(cap); ft=font(1,44); tw=cd.textlength(l,font=ft); cd.rounded_rectangle([(W-tw)/2-36,14,(W+tw)/2+36,104],18,fill=ac+(255,)); cd.text(((W-tw)/2,59),l,font=ft,fill='white',anchor='lm'); cap=np.array(cap)
        nf=int(hold*FPS); mv=13
        for j in range(nf):
            if j<=mv:
                e=1-(1-j/mv)**3; fr=base.copy(); paste(fr,sp,tx+(1-e)*1050,ty)
                if j==mv: base=fr.copy()
                paste(fr,cap,0,1160); last=fr
            put(last)
    end=Image.new('RGB',(W,H),ink); d=ImageDraw.Draw(end); f=84
    while d.textlength(v['head'],font=font(1,f))>980: f-=2
    ctext(d,430,v['head'],font(1,f),'white')
    ctext(d,570,FOOT.get(k,'105 pages')+' in US Letter and A4',font(0,46),'white'); ctext(d,650,'Instant download PDF, print at home',font(0,46),'white')
    if k in SAMPLE|{'weekly','budget'}: ctext(d,750,'Sample writing shown. Pages come blank.',font(0,34),'white')
    ctext(d,1190,'MS Global Design',font(1,40),'white'); end=np.array(end)
    for i in range(8): put(cv2.addWeighted(last,1-(i+1)/8,end,(i+1)/8,0))
    put(end,int(1.9*FPS)); p.stdin.close(); p.wait()
ks=sys.argv[1:] or [k for k in T if T[k]['vid']]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as q: q.map(make,ks)
