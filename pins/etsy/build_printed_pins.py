import subprocess,os,html,sys
from playwright.sync_api import sync_playwright
F='/home/claude/home-blog/pins/template/'
# key: id, layout, title lines, sub, footer, pages[(src,page,label)], colors (bg, ink, accent), props
P={
'weekly':(4634218827,'binder',['2027 Weekly','Planner'],'Printable, Monday start','123 pages',[('weekly',17,'Weekly page'),('weekly',4,'Monthly calendar'),('weekly',3,'Year at a glance'),('weekly',2,'2027 goals')],('#e9dfd0','#1f4d3a','#d9704f'),'pen'),
'newyear':(4633527146,'clip',['New Year','Reflection','Journal 2027'],'Look back, set goals, plan each month','50 pages',[('newyear',8,'Monthly plan + habits'),('newyear',3,'Looking back at 2026'),('newyear',6,'My goals for 2027'),('newyear',9,'Monthly review')],('#dfe6dc','#2f5d4a','#e07a5f'),'pen'),
'budget':(4635019904,'binder',['Monthly Budget','Planner'],'Undated printable with bill tracker','105 pages',[('budget',6,'Budget plan'),('budget',9,'Bill tracker'),('budget',12,'Savings tracker'),('budget',8,'Bill calendar')],('#dbe5e8','#1f4e63','#e09a3e'),'pen'),
'mazes':(4634220864,'desk',['Winter Mazes','for Kids'],'36 printable mazes, ages 4 to 8','36 mazes + answers',[('mazes',3,'Easy'),('mazes',15,'Medium'),('mazes',30,'Tricky')],('#d6e6f2','#1f4b99','#d64545'),'crayon'),
'declutter':(4634219593,'clip',['30 Day','Declutter','Challenge'],'Daily tasks, checklists and tracker','17 pages',[('declutter',14,'30-day tracker'),('declutter',15,'Room checklist'),('declutter',5,'Daily tasks'),('declutter',16,'Donation log')],('#efe3d2','#1f4e63','#e0893e'),'pen'),
'meal':(4635020636,'clip',['Weekly Meal','Planner'],'With grocery list and freezer list','20 pages',[('meal',16,'My week'),('meal',17,'Grocery list'),('meal',19,'Freezer list'),('meal',14,'Sample weeks')],('#f0e2cf','#8a3324','#d99a2b'),'pen'),
'plants':(4632879719,'desk',['Houseplant','Care Guide'],'15 easy plants for beginners','16 pages',[('plants',12,'Quick reference'),('plants',7,'Plant care cards'),('plants',14,'Care calendar')],('#dde8d8','#1f5a3d','#d9734a'),'pen'),
'gratitude':(4632885472,'binder',['Gratitude','Journal'],'90 days of simple printable prompts','105 pages',[('gratitude',3,'Daily page'),('gratitude',10,'Weekly review'),('gratitude',2,'How to use it')],('#efe4dc','#4f7560','#d98b6a'),'pen'),
'scissor':(4635019044,'desk',['Scissor Skills','Workbook'],'Preschool cutting practice, ages 3 to 5','40 activities',[('scissor',4,'Little snips'),('scissor',17,'Zigzags'),('scissor',23,'Spiral snake')],('#f6e7c8','#14808a','#ee6c4d'),'scissors'),
'dot':(4632876183,'desk',['Dot to Dot','for Kids'],'40 printable pages, ages 4 to 8','40 pictures + answers',[('dot',22,'Tricky'),('dot',8,'Easy'),('dot',42,'Answers')],('#fbe5d0','#1f6fb8','#ef6a4a'),'crayon'),
'sudoku':(4634220222,'clip',['Large Print','Sudoku'],'100 puzzles for seniors, easy to medium','100 puzzles + solutions',[('sudoku',3,'One big grid per page'),('sudoku',60,'Medium'),('sudoku',4,'Easy'),('sudoku',103,'Solutions')],('#efe2c6','#17494d','#d9902f'),'pen'),
'numsearch':(4635018254,'desk',['Large Print','Number Search'],'100 printable puzzles for seniors','100 puzzles + answers',[('numsearch',3,'Easy'),('numsearch',60,'Challenge'),('numsearch',104,'Answers')],('#e3e1f0','#34398b','#e8783a'),'pen'),
'ws1':(4632092595,'clip',['Large Print','Word Search'],'100 easy puzzles for seniors','100 puzzles + answers',[('ws1',2,'Big, clear letters'),('ws1',10,'100 themes'),('ws1',103,'Answers')],('#e6dccb','#2b2b2b','#b5493a'),'pen'),
'ws2':(4633500336,'binder',['Large Print','Word Search 2'],'100 more easy puzzles for seniors','100 puzzles + answers',[('ws2',2,''),('ws2',23,''),('ws2',103,'Answers in the back')],('#d9e3e6','#23414f','#c9673f'),'pen'),
'peri':(4644044186,'clip',['Perimenopause','Symptom','Tracker'],'90 days, with doctor visit summary','31 pages',[('peri',5,'Weekly log'),('peri',9,'Monthly pattern map'),('peri',4,'Symptom check-in'),('peri',26,'Doctor visit summary')],('#f3e4da','#3f6f60','#d9735a'),'pen'),
'hotflash':(4644044950,'binder',['Hot Flash and','Sleep Log'],'12 week printable tracker','25 pages',[('hotflash',4,'Hot flash log'),('hotflash',10,'Sleep diary'),('hotflash',16,'Trigger finder')],('#dfe9e3','#3f6f60','#d9735a'),'pen'),
'hrt':(4644052457,'clip',['HRT Tracker','Printable'],'Dose log, side effects, questions to ask','19 pages',[('hrt',4,'Daily dose log'),('hrt',3,'Treatment overview'),('hrt',10,'Side effects log'),('hrt',16,'Doctor visit summary')],('#efe2dc','#3f6f60','#cf6a52'),'pen'),
'work':(4644046258,'binder',['Menopause','at Work Planner'],'Plan your week around your energy','18 pages',[('work',4,'Work week'),('work',12,'Energy and focus map'),('work',14,'Adjustments checklist')],('#e4e6dc','#3f6f60','#d9735a'),'pen'),
'bundle':(4644046906,'grid',['Menopause','Planner Bundle'],'4 printable workbooks in one download','93 pages',[('peri',5,'Symptom tracker'),('hotflash',10,'Hot flash and sleep log'),('hrt',4,'HRT tracker'),('work',12,'Work planner')],('#f1e3d8','#3f6f60','#d9735a'),''),
'hosting':(4633527646,'clip',['Holiday','Hosting Planner'],'Menu, guests, shopping and timeline','15 pages',[('hosting',4,'4-week countdown'),('hosting',13,'Menu planner'),('hosting',12,'Guest list'),('hosting',14,'Shopping list')],('#e9dcc9','#1d5138','#b93a35'),'pen'),
'xmasdot':(4633504600,'desk',['Christmas','Dot to Dot'],'24 printable pages, ages 4 to 8','24 pictures + answers',[('xmasdot',16,'Tricky'),('xmasdot',3,'Easy'),('xmasdot',20,'Tricky')],('#dcebdd','#1c6b45','#cf3b37'),'crayon'),
'xmasws':(4633504006,'binder',['Christmas','Word Search'],'Large print, 40 easy puzzles','40 puzzles + answers',[('xmasws',2,''),('xmasws',15,''),('xmasws',43,'Answers in the back')],('#eadfd0','#1d5138','#b93a35'),'pen'),
}
def pg(s,n):
    f=f'pg/{s}-{n}.png'
    if not os.path.exists(f):
        subprocess.run(['pdftoppm','-r','110','-f',str(n),'-l',str(n),'-singlefile','-png',f'pdf/{s}.pdf',f[:-4]],check=True)
    return 'file://'+os.path.abspath(f)
def sheet(p,x,y,w,r,z,lab='tl',extra=''):
    s,n,l=p; h=w*11/8.5
    pos={'tl':'left:-14px;top:-34px','bl':'left:-14px;bottom:26px','br':'right:-14px;bottom:26px','tr':'right:-14px;top:-34px','bc':'left:50%;transform:translateX(-50%);bottom:-20px','':'display:none'}[lab]
    return f'<div class="sh" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg);z-index:{z};{extra}"><img src="{pg(s,n)}">{f'<span class="lb" style="{pos}">{html.escape(l)}</span>' if l else ''}</div>'
def tag(l,y,side,r=0): return f'<span class="lb" style="{side}:26px;top:{y}px;z-index:8;transform:rotate({r}deg)">{html.escape(l)}</span>'
def pen(x,y,r,c,L=420): return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:9;filter:drop-shadow(5px 9px 6px rgba(40,25,10,.32))" width="{L}" height="34" viewBox="0 0 420 34"><rect x="46" y="5" width="350" height="24" rx="11" fill="{c}"/><rect x="60" y="9" width="320" height="5" rx="2.5" fill="#fff" opacity=".35"/><path d="M50 6 L8 17 L50 28Z" fill="#d9d4cb"/><path d="M16 15 L2 17 L16 19Z" fill="#333"/><rect x="300" y="0" width="92" height="7" rx="3" fill="#cfc9bd"/></svg>'
def crayon(x,y,r,c): return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:9;filter:drop-shadow(4px 7px 5px rgba(40,25,10,.3))" width="270" height="40" viewBox="0 0 270 40"><path d="M52 6 L14 14 Q6 20 14 26 L52 34Z" fill="{c}"/><rect x="50" y="3" width="212" height="34" rx="5" fill="{c}"/><rect x="78" y="3" width="160" height="34" fill="#fff" opacity=".22"/><rect x="86" y="3" width="6" height="34" fill="#222" opacity=".45"/><rect x="224" y="3" width="6" height="34" fill="#222" opacity=".45"/></svg>'
def sciss(x,y,r): return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:9;filter:drop-shadow(4px 8px 5px rgba(40,25,10,.3))" width="330" height="190" viewBox="0 0 330 190"><path d="M120 86 L318 40 Q326 40 322 48 L140 112Z" fill="#cdd3d6"/><path d="M120 104 L318 150 Q326 150 322 142 L140 78Z" fill="#e4e8ea"/><circle cx="136" cy="95" r="8" fill="#7d868a"/><ellipse cx="66" cy="48" rx="46" ry="32" fill="none" stroke="#ee6c4d" stroke-width="20" transform="rotate(20 66 48)"/><ellipse cx="66" cy="142" rx="46" ry="32" fill="none" stroke="#ee6c4d" stroke-width="20" transform="rotate(-20 66 142)"/></svg>'
def page(k):
    id_,lay,t,sub,cnt,ps,(bg,ink,ac),prop=P[k]
    n=len(t); fs=min(int(900/max(len(x) for x in t)/.60),118 if n<3 else 98)
    top=70+n*fs*1.02+78  # end of the text block
    T=int(top)+34; b=''
    avail=1385-T
    if lay=='clip':
        w=min(610,(avail-100)*8.5/11); h=w*11/8.5; x=500-w/2; y=T+62
        sw=w*.80
        b+=sheet(ps[1],34,T+46,sw,-6,1,''); b+=sheet(ps[2],1000-34-sw,T+46,sw,6,1,''); b+=tag(ps[1][2],T-2,'left',-2)+tag(ps[2][2],T-2,'right',2)
        b+=f'<div style="position:absolute;left:{x-26}px;top:{y-34}px;width:{w+52}px;height:{h+62}px;background:linear-gradient(135deg,#a9784d,#8d5f39);border-radius:20px;z-index:3;box-shadow:0 22px 40px rgba(50,30,10,.38)"></div>'
        b+=sheet(ps[0],x,y,w,0,4,'bl','box-shadow:0 2px 5px rgba(0,0,0,.25);')
        b+=f'<div style="position:absolute;left:400px;top:{y-62}px;width:200px;height:62px;background:linear-gradient(#e8eaeb,#a9afb3);border-radius:16px 16px 8px 8px;z-index:6;box-shadow:0 5px 9px rgba(0,0,0,.3)"><i style="position:absolute;left:86px;top:12px;width:28px;height:28px;border-radius:50%;background:#7b563a"></i></div>'
        b+=pen(690,1300,-62,ac,380) if prop=='pen' else ''
    elif lay=='binder':
        w=446; h=w*11/8.5; y=T+34
        b+=f'<div style="position:absolute;left:22px;top:{y-22}px;width:956px;height:{h+44}px;background:{ink};border-radius:18px;z-index:2;box-shadow:0 22px 40px rgba(50,30,10,.38)"></div>'
        b+=sheet(ps[0],44,y,w,0,3,'bl'); b+=sheet(ps[1],510,y,w,0,3,'br')
        for f in(.14,.5,.86): b+=f'<div style="position:absolute;left:468px;top:{y+h*f}px;width:64px;height:20px;border-radius:12px;background:linear-gradient(#f4f5f6,#9ba1a5);z-index:6;box-shadow:0 3px 4px rgba(0,0,0,.35)"></div>'
        y2=y+h+72; sw=390
        if len(ps)>3: b+=sheet(ps[2],85,y2,sw,-4,1,'tl')+sheet(ps[3],530,y2,sw,4,1,'tr')
        else: b+=sheet(ps[2],210,y2,500,-3,1,'tl')
        b+=pen(640,y2+110,-38,ac,380) if len(ps)<4 else ''
    elif lay=='desk':
        w=min(600,(avail-120)*8.5/11*.86); sw=w*.82
        b+=sheet(ps[1],44,T+44,sw,-5,1,''); b+=sheet(ps[2],1000-44-sw,T+44,sw,5,2,''); b+=tag(ps[1][2],T+2,'left',-3)+tag(ps[2][2],T+2,'right',3)
        b+=sheet(ps[0],500-w/2,1385-w*11/8.5-34,w,-1.5,4,'bl')
        if prop=='pen': b+=pen(660,1240,-55,ac,380)
        if prop=='crayon': b+=crayon(738,1215,-62,'#e4572e')+crayon(20,1235,58,'#3b8ed0')+crayon(752,1290,-20,'#f2b134')
        if prop=='scissors': b+=sciss(690,1190,-140)
    else:
        w=452; h=w*11/8.5
        for i,p in enumerate(ps): b+=sheet(p,[30,518][i%2],T+46+(i//2)*(avail-60)/2,w,[-1.5,1.5,1,-1][i],3+i//2,'tl' if i%2==0 else 'tr')
    return f'''<meta charset=utf8><style>
@font-face{{font-family:P;src:url(file://{F}Poppins-Bold.ttf);font-weight:700}}@font-face{{font-family:P;src:url(file://{F}Poppins-Medium.ttf);font-weight:500}}
*{{margin:0;box-sizing:border-box}}body{{width:1000px;height:1500px;overflow:hidden;position:relative;background:{bg};font-family:P}}
.sh{{position:absolute;background:#fff;box-shadow:0 3px 5px rgba(50,30,10,.18),0 16px 30px rgba(50,30,10,.28)}}.sh img{{width:100%;height:100%;display:block}}
.lb{{position:absolute;background:{ac};color:#fff;font-weight:700;font-size:27px;line-height:1;padding:12px 18px 11px;border-radius:9px;white-space:nowrap;box-shadow:0 4px 8px rgba(0,0,0,.2)}}
h1{{position:absolute;top:58px;left:0;width:1000px;text-align:center;color:{ink};font-size:{fs}px;line-height:1.02;font-weight:700;letter-spacing:-.02em}}
.s{{position:absolute;top:{70+n*fs*1.02+6}px;width:1000px;text-align:center;color:{ink};font-size:38px;font-weight:500}}
.f{{position:absolute;bottom:0;left:0;width:1000px;height:112px;background:{ink};color:#fff;z-index:20;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:35px;line-height:1.25}}.f b{{font-weight:500;font-size:25px}}
</style><h1>{'<br>'.join(t)}</h1><div class=s>{sub}</div>{b}<div class=f><span>{cnt} &nbsp;|&nbsp; Instant download PDF</span><b>Print at home: US Letter{', A4, A5' if k in('peri','hotflash','hrt','work','bundle') else ' and A4'}</b></div>'''
ks=sys.argv[1:] or list(P)
if __name__=='__main__':
  with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); g=br.new_page(viewport={'width':1000,'height':1500})
    for k in ks:
        open('t.html','w').write(page(k)); g.goto('file://'+os.path.abspath('t.html')); g.wait_for_timeout(250); g.screenshot(path=f'out/{k}.jpg',type='jpeg',quality=90)
  from PIL import Image
  for s in range(0,len(ks),6):
    c=Image.new('RGB',(3*510,2*760),'#fff')
    for i,k in enumerate(ks[s:s+6]): c.paste(Image.open(f'out/{k}.jpg').resize((500,750)),((i%3)*510,(i//3)*760))
    c.save(f'prev{s//6}.jpg',quality=88)
