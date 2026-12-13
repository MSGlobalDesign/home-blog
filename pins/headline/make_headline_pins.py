from PIL import Image, ImageDraw, ImageFont
import sys, textwrap
D="/mnt/user-data/uploads/Downloads/"
FB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; FS="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
pins=[
 ("kitchen1","pin_20261208_B0B3WSZ3QP.jpg","Small Kitchen Cabinet Fixes","4 organizers that save space"),
 ("kitchen2","pin2_20261208_B098376KLD.jpg","Spice Rack Ideas for Tiny Kitchens","Racks that free up shelf space"),
 ("desk1","pin2_20261208_B00846FO0I.jpg","Hide the Cable Mess","Desk ideas for small spaces"),
 ("desk2","pin_20261208_B09PL5BP72.jpg","Hide Cords Behind the TV","Cable boxes for small rooms"),
 ("bed1","pin2_20261208_B0DHZMRZK7.jpg","Small Bedroom Storage Ideas","Under the bed, behind the door"),
 ("bed2","pin_20261208_B01D58DRVC.jpg","Entryway Storage for Tight Spaces","Shoes off the floor"),
]
for key,f,h,sub in pins:
    im=Image.open(D+f).convert("RGB")
    w,hh=im.size; t=2/3
    if w/hh>t: nw=int(hh*t); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,hh))
    else: nh=int(w/t); im=im.crop((0,0,w,nh))
    im=im.resize((1000,1500),Image.LANCZOS)
    ov=Image.new("RGBA",(1000,1500),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle([0,0,1000,420],fill=(250,246,240,235))
    d.rectangle([0,416,1000,424],fill=(181,101,29,255))
    ft=ImageFont.truetype(FB,86); fs=ImageFont.truetype(FS,38)
    lines=textwrap.wrap(h,18)[:3]
    y=60
    for l in lines:
        wd=d.textlength(l,font=ft); d.text(((1000-wd)/2,y),l,font=ft,fill=(40,30,25,255)); y+=100
    wd=d.textlength(sub,font=fs); d.text(((1000-wd)/2,y+20),sub,font=fs,fill=(110,70,30,255))
    im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB")
    im.save(f"out/{key}.jpg",quality=88)
# contact sheet
ims=[Image.open(f"out/{k}.jpg").resize((333,500)) for k,_,_,_ in pins]
cs=Image.new("RGB",(333*3,1000),"white")
for i,m in enumerate(ims): cs.paste(m,((i%3)*333,(i//3)*500))
cs.save("out/sheet.jpg")
