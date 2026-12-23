import os,sys
import etsy as E
from allcfg import T
from playwright.sync_api import sync_playwright
L=lambda ys,ts,x=54:[(x,y-3.5,t) for y,t in zip(ys,ts)]
OV=E.OV
OV[('gratitude',3)]=[(343+47,69,'01'),(343+90,69,'02'),(343+150,69,'2027')]+L([161,191,221],['Hot tea before work','A long call with my sister','Sunshine at lunch'],82)+L([289,319],['The old bike works again, and I','rode it all the way to the park.'])+L([417],['Mr. Lee, for fixing the gate'])+L([515],['Rain on the kitchen window'])+L([643],['Saturday breakfast with everyone'])
OV[('newyear',8)]=L([164],['Slow mornings and less screen time'])+L([262,293,323],['Walk 20 minutes a day','Read two books','Save for the summer trip'],82)+L([391,421],["Jan 9: Mum's birthday",'Jan 23: hiking with Tom'])+[(54,529,'Walk'),(54,553.5,'Read'),(54,578,'Water')]
BOX=[(0,[1,2,3,5,6,7,9,10,11,12]),(1,[1,3,4,6,8,10,12]),(2,[1,2,3,4,5,6,8,9,10,11,12])]
OV[('meal',16)]=[(118,110.5,'January 4 to 10')]
rows=[('Late work','Tomato pasta','Defrost sauce'),('Free','Veggie stir fry','Chop peppers'),('Gym, 6 pm','Soup and toast',''),('Free','Tacos','Cook the beans'),('Movie night','Homemade pizza','Make the dough'),('Guests','Roast chicken',''),('Rest','Leftovers','')]
for i,r in enumerate(rows):
    for x,t in zip((115,247,433),r):
        if t: OV[('meal',16)].append((x,173+36*i,t))
OV[('meal',16)]+=[(68,485,'Spinach'),(288,485,'Tomato pasta'),(68,508,'Half an onion'),(288,508,'Soup'),(118,641,'Eggs on toast'),(118,664,'Freezer curry')]
OV[('declutter',14)]=[]
for d in range(1,14): 
    r=(d-1)//2; OV[('declutter',14)].append(((63 if d%2 else 311)+1,144.5+30*r,'\u2713'))
_s=E.sheet
def sheet(s,n,x,y,w,r=0,z=3,fill=True,crop=None):
    h=_s(s,n,x,y,w,r,z,fill,crop)
    if (s,n)==('newyear',8) and fill:
        k=w/612; o=''
        for row,ds in BOX:
            for d in ds: o+=f'<i style="position:absolute;left:{(158.6+(d-1)*13.03)*k}px;top:{(511+row*24.4)*k}px;width:{12.4*k}px;height:{21*k}px;background:#7fa08e;opacity:.75"></i>'
        h=h.replace('</div>',o+'</div>')
    return h
E.sheet=sheet
SAMPLE={'gratitude','newyear','meal','declutter'}
CNT={k:None for k in T}
def lab(t,x,y,ac): return f'<span style="position:absolute;left:{x}px;top:{y}px;z-index:9;background:{ac};color:#fff;font-weight:700;font-size:25px;line-height:1;padding:11px 16px 10px;border-radius:9px;box-shadow:0 3px 7px rgba(0,0,0,.2)">{t}</span>'
def fit(t,m=88): return min(m,int(960/(len(t)*.585)))
FOOT={'weekly':'123 pages','newyear':'50 pages','mazes':'36 mazes','declutter':'17 pages','meal':'20 pages','plants':'16 pages','gratitude':'105 pages','scissor':'40 activities','dot':'40 pictures','sudoku':'100 puzzles','numsearch':'100 puzzles','ws1':'100 puzzles','ws2':'100 puzzles','hosting':'15 pages','xmasdot':'24 pictures','xmasws':'40 puzzles','peri':'31 pages','hotflash':'25 pages','hrt':'19 pages','work':'18 pages','bundle':'93 pages'}
def main(k):
    v=T[k]; bg,ink,ac=v['col']; ac=dk(ac)
    if k=='bundle':
        b=''
        for i,(s,n,l) in enumerate([('peri',5,'Symptom tracker'),('hotflash',10,'Hot flash + sleep log'),('hrt',4,'HRT tracker'),('work',12,'Work planner')]):
            x=[40,520][i%2];y=[318,690][i//2]; b+=sheet(s,n,x,y,440,0,3,False,340)+lab(l,x-10,y+296,ac)
        return E.page(bg,ink,v['head'],fit(v['head']),v['sub'],b+f'<div class=n style="top:1062px">93 pages in US Letter, A4 and A5. Print at home.</div>')
    note=' Sample writing shown, comes blank.' if k in SAMPLE else ' Instant download PDF.'
    return E.page(bg,ink,v['head'],fit(v['head']),v['sub'],E.binder([(k,n) for n in v['hero']],318,440,ink)+E.chips(v['chips'],955,ac)+f'<div class=n style="top:1050px">{FOOT[k]}, print at home.{note}</div>')
def dk(c): # darken light accents so white text reads
    r,g,b=[int(c[i:i+2],16) for i in(1,3,5)]
    lum=lambda r,g,b:sum(w*((x/255)/12.92 if x/255<=.03928 else ((x/255+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),(r,g,b)))
    while 1.05/(lum(r,g,b)+.05)<4.0: r,g,b=[int(x*.95) for x in(r,g,b)]
    return f'#{r:02x}{g:02x}{b:02x}'
def inside(k):
    v=T[k]; bg,ink,ac=v['col']; ac=dk(ac); b=''
    for i,(n,l) in enumerate(v['inside']):
        x=[40,520][i%2];y=[292,714][i//2]; b+=sheet(k,n,x,y,440,0,3,False,392)+lab(l,x-10,y+346,ac)
    return E.page(bg,ink,"What's inside",84,'Real pages from the PDF',b)
if __name__=='__main__':
  ks=[k for k in T if k not in('weekly','budget')]
  with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=br.new_page(viewport={'width':1000,'height':1250},device_scale_factor=2)
    def shot(h,f): open('t.html','w').write(h); g.goto('file://'+os.path.abspath('t.html')); g.wait_for_timeout(200); g.screenshot(path=f,type='jpeg',quality=87)
    for k in ks:
        shot(main(k),f'etsyout/{k} 1.jpg')
        if T[k]['inside']: shot(inside(k),f'etsyout/{k} 2.jpg')
    # page renders for the videos
    g2=br.new_page(viewport={'width':760,'height':984})
    for k,v in T.items():
        for n,_ in v['vid']:
            h=E.page('#fff','#000','',10,'',sheet(k,n,0,0,760)).replace('box-shadow:0 3px 5px rgba(50,30,10,.18),0 14px 26px rgba(50,30,10,.26)','')
            open('t.html','w').write(h); g2.goto('file://'+os.path.abspath('t.html')); g2.wait_for_timeout(120); g2.screenshot(path=f'shp/{k}-{n}.png')
  from PIL import Image
  fs=[f'etsyout/{k} {j}.jpg' for k in ks for j in(1,2) if os.path.exists(f'etsyout/{k} {j}.jpg')]
  for s in range(0,len(fs),20):
    c=Image.new('RGB',(5*330,4*330),'white')
    for i,f in enumerate(fs[s:s+20]): c.paste(Image.open(f).crop((0,250,2000,2250)).resize((324,324)),((i%5)*330,(i//5)*330))
    c.save(f'ap{s//20}.jpg',quality=90)
