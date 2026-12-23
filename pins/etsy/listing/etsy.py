import os,subprocess
from playwright.sync_api import sync_playwright
F='/home/claude/home-blog/pins/template/'; C=os.path.abspath('fonts/fontsource-caveat-5.3.1/package/files/caveat-latin-600-normal.woff2')
def pg(s,n):
    f=f'pg/hi_{s}-{n}.png'
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r','170','-f',str(n),'-l',str(n),'-singlefile','-png',f'pdf/{s}.pdf',f[:-4]],check=True)
    return 'file://'+os.path.abspath(f)
# overlays: (x, baseline y, text) in PDF points
def amt(rows,y0,x1=325,x2=456,step=22.3): return [t for i,(a,b) in enumerate(rows) for t in((x1,y0+i*step,a),(x2,y0+i*step,b))]
B6=[(472,65,'January')]+[(50,152.5,'Salary'),(50,174.8,'Weekend job')]+amt([('3,200','3,200'),('350','410')],152.5)+amt([('3,550','3,610')],241.5)
B6+=[(50,413,'Car loan'),(50,435.4,'Gym')]+amt([('1,150','1,150'),('160','148'),('85','85'),('120','120'),('240','240'),('35','35')],324)+amt([('1,790','1,778')],480.5)
B6+=amt([('3,550','3,610'),('1,790','1,778'),('1,100','1,046'),('400','500'),('260','286')],563)
bl=[('Rent','1','1,150','1'),('Electricity','5','82','4'),('Water','8','66','8'),('Phone','12','35','12'),('Internet','14','50','14'),('Car loan','15','240','15'),('Insurance','20','120',''),('Gym','25','35','')]
B9=[(472,65,'January')]
for i,(n,d,a,p) in enumerate(bl):
    y=140.5+i*23.8; B9+=[(50,y,n),(252,y,'Jan '+d),(342,y,a)]+([(430,y,'Jan '+p),(530,y,'\u2713')] if p else [])
L=lambda y0,ts,x=54:[(x,y0+i*26,t) for i,t in enumerate(ts)]
W1=[(226,131,'Get the hall closet done')]+L(207,['Team call, 10 am','Post the parcel','Leftovers for dinner'])+L(340,['Dentist, 3:30 pm','Library books back'])+L(473.5,['Plan the birthday party','Order the cake','Walk with Anna, 6 pm'])+L(606.5,['Pay the phone bill','Movie night'])
W2=L(162,['Lunch with Sam','Pack for the trip'])+L(270,['Hall closet, 10 to 12','Grocery run'])+L(377,['Family lunch','Plan next week'])+L(485.5,['Book the car service','Call the plumber','Buy birthday candles','Return the jacket'],76)+[(50,484.5,'\u2713'),(50,510.5,'\u2713')]+L(643,['Party is at 4 pm on the 23rd!'])
OV={('budget',6):B6,('budget',9):B9,('weekly',21):W1,('weekly',22):W2}
def sheet(s,n,x,y,w,r=0,z=3,fill=True,crop=None):
    k=w/612; o=''
    if fill:
        for X,Y,t in OV.get((s,n),[]):
            ck=t=='\u2713'
            o+=f'<span class=h style="left:{X*k}px;top:{(Y-(17 if ck else 20))*k}px;font-size:{(19 if ck else 21)*k}px;line-height:{24*k}px;{"font-family:DejaVu Sans" if ck else ""}">{t}</span>'
    return f'<div class=sh style="left:{x}px;top:{y}px;width:{w}px;height:{crop or w*11/8.5}px;transform:rotate({r}deg);z-index:{z}"><img src="{pg(s,n)}">{o}</div>'
def binder(p,y,w,ink):
    h=w*11/8.5; x1=500-w-18; b=f'<div style="position:absolute;left:{x1-22}px;top:{y-22}px;width:{2*w+80}px;height:{h+44}px;background:{ink};border-radius:18px;z-index:2;box-shadow:0 20px 38px rgba(50,30,10,.38)"></div>'
    b+=sheet(*p[0],x1,y,w)+sheet(*p[1],518,y,w)
    for f in(.14,.5,.86): b+=f'<div style="position:absolute;left:468px;top:{y+h*f}px;width:64px;height:20px;border-radius:12px;background:linear-gradient(#f4f5f6,#9ba1a5);z-index:6;box-shadow:0 3px 4px rgba(0,0,0,.35)"></div>'
    return b
def chips(ts,y,ink): return f'<div class=c style="top:{y}px">'+''.join(f'<span style="background:{ink}">{t}</span>' for t in ts)+'</div>'
def page(bg,ink,title,fs,sub,body):
    return f'''<meta charset=utf8><style>@font-face{{font-family:P;src:url(file://{F}Poppins-Bold.ttf);font-weight:700}}@font-face{{font-family:P;src:url(file://{F}Poppins-Medium.ttf);font-weight:500}}@font-face{{font-family:H;src:url(file://{C})}}
*{{margin:0;box-sizing:border-box}}body{{width:1000px;height:1250px;overflow:hidden;position:relative;background:{bg};font-family:P}}
.sh{{position:absolute;background:#fff;overflow:hidden;box-shadow:0 3px 5px rgba(50,30,10,.18),0 14px 26px rgba(50,30,10,.26)}}.sh img{{width:100%;display:block}}.h{{position:absolute;font-family:H;color:#24418e;white-space:nowrap}}
h1{{position:absolute;top:140px;width:1000px;text-align:center;font-size:{fs}px;line-height:1;letter-spacing:-.02em;color:{ink}}}.s{{position:absolute;top:{140+fs+12}px;width:1000px;text-align:center;font-size:34px;font-weight:500;color:{ink}}}
.c{{position:absolute;width:1000px;display:flex;gap:16px;justify-content:center;z-index:9}}.c span{{color:#fff;font-weight:700;font-size:29px;padding:14px 22px 12px;border-radius:12px}}
.n{{position:absolute;width:1000px;text-align:center;font-size:25px;font-weight:500;color:{ink}}}</style><h1>{title}</h1><div class=s>{sub}</div>{body}'''
G='#1f4d3a';T='#1f4e63'
D={
'weekly 1':page('#e9dfd0',G,'2027 Weekly Planner',86,'Printable PDF, Monday start',binder([('weekly',21),('weekly',4)],318,440,G)+chips(['53 dated weeks','12 monthly calendars','Letter + A4'],955,'#c95f40')+'<div class=n style="top:1050px">123 pages, print at home. Sample writing shown, comes blank.</div>'),
'weekly 2':page('#e9dfd0',G,'One week, two pages',86,'A space for every day, plus to-dos and notes',binder([('weekly',21),('weekly',22)],318,440,G)+'<div class=n style="top:955px;font-size:32px;font-weight:700">See it filled in</div><div class=n style="top:1005px">Sample writing for example. Your planner comes blank.</div>'),
'budget 1':page('#dbe5e8',T,'Monthly Budget Planner',79,'Printable PDF with bill tracker, start any month',binder([('budget',6),('budget',9)],318,440,T)+chips(['12 undated months','Savings + debt pages','Letter + A4'],955,'#b87414')+'<div class=n style="top:1050px">105 pages, print at home. Sample writing shown, comes blank.</div>'),
'budget 2':page('#dbe5e8',T,'See it filled in',90,'Know what is left over every month',sheet('budget',6,190,318,620,0,3,True,740)+'<div class=n style="top:1078px;z-index:9">Sample writing for example. Your planner comes blank.</div>'),
}
if __name__=='__main__':
  with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1000,'height':1250},device_scale_factor=2)
    for k,h in D.items():
        open('t.html','w').write(h); g.goto('file://'+os.path.abspath('t.html')); g.wait_for_timeout(300); g.screenshot(path=f'etsyout/{k}.jpg',type='jpeg',quality=88)
  from PIL import Image
  c=Image.new('RGB',(1640,1030),'white')
  for i,k in enumerate(D): c.paste(Image.open(f'etsyout/{k}.jpg').resize((800,1000)) if 0 else Image.open(f'etsyout/{k}.jpg').resize((400,500)),(10+i*408,10))
  for i,k in enumerate(D): c.paste(Image.open(f'etsyout/{k}.jpg').crop((0,250,2000,2250)).resize((400,400)),(10+i*408,530))
  c.save('ep.png')
