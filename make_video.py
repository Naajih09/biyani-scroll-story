from PIL import Image, ImageDraw, ImageFont
import math, subprocess, os
W,H,FPS=1080,1920,24
INK=(15,23,42); EM=(4,120,87); VIV=(16,185,129); GOLD=(245,158,11); GOLD2=(251,191,36); SLATE=(71,85,105); WHITE=(255,255,255)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(p,s): return ImageFont.truetype(p,s)
def rr(d,box,r,fill=None,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(d,text,font,maxw):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def text(d,xy,s,font,fill,maxw=None,lh=1.12,anchor_x=None):
    x,y=xy; lines=wrap(d,s,font,maxw) if maxw else [s]
    for ln in lines:
        xx=x-(d.textlength(ln,font=font)/2 if anchor_x=='c' else 0)
        d.text((xx,y),ln,font=font,fill=fill); y+=font.size*lh
    return y
def ease(p): return 1-(1-p)**3
scenes=[
 ("FULL SHOP.","But where is the profit?","Watch one day."),
 ("SHUTTER UP.","Stock ready. Biyani open.","Shop open · 8:00am"),
 ("FIRST SALE.","Order lands on WhatsApp.","₦19,500 order"),
 ("INVOICE SENT.","Clear items. Clear total.","Invoice #1042"),
 ("PART-PAYMENT","₦10,000 paid. Balance ₦9,500 clear.","Sold ≠ paid"),
 ("STOCK MOVES.","Counted down. Reorder alert on.","6 left"),
 ("EXPENSES OUT.","Delivery, transport — recorded.","₦6,200 today"),
 ("PROFIT CLEAR.","Day close: one honest number.","₦21,300 profit"),
 ("KNOW YOUR MONEY.","biyani.com.ng · Biyani by NaajihBiz","Which part is hardest to track?"),
]
DUR=3.2; total=int(DUR*len(scenes)*FPS)
logo=Image.open(os.path.expanduser("~/workspace/biyani-scroll-story/assets/logo.png")).convert("RGBA").resize((92,92))
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-f","lavfi","-i","sine=frequency=261.63:duration=30","-filter_complex",
 "[1:a]volume=0.0[a]","-map","0:v","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium","-c:a","aac","-shortest",
 os.path.expanduser("~/workspace/biyani-scroll-story/biyani-scroll-story-silent-music-pending-voice.mp4")],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
# NOTE audio replaced in second pass with synth track
for frame in range(total):
    t=frame/FPS; si=min(int(t/DUR),len(scenes)-1); p=ease(min((t-si*DUR)/1.1,1))
    img=Image.new("RGB",(W,H),WHITE); d=ImageDraw.Draw(img,"RGBA")
    # bg glows
    for cx,cy,r,col in [(540,180,520,(209,250,229,255)),(980,1750,460,(254,243,199,255))]:
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
    img.paste(logo,(64,64),logo); d.text((172,88),"Biyani",font=f(B,44),fill=INK)
    d.text((W-64-d.textlength("biyani.com.ng",font=f(B,30)),96),"biyani.com.ng",font=f(B,30),fill=EM)
    title,sub,chip=scenes[si]
    y=250+(1-p)*70
    text(d,(540,y),title,f(B,88 if len(title)<14 else 74),INK,maxw=940,anchor_x='c')
    text(d,(540,y+210),sub,f(R,42),SLATE,maxw=900,anchor_x='c')
    # shop
    sx,sy,sw,sh=130,760,820,760
    bounce=int(math.sin(t*3)*8)
    rr(d,[sx,sy+bounce,sx+sw,sy+sh+bounce],46,fill=INK)
    text(d,(540,sy+34+bounce),"BIYANI SHOP",f(B,46),GOLD2,anchor_x='c')
    # awning
    for i in range(9):
        col=[VIV,WHITE,GOLD][i%3]; x=sx+50+i*80
        d.polygon([(x,sy+120+bounce),(x+80,sy+120+bounce),(x+68,sy+205+bounce),(x+12,sy+205+bounce)],fill=col)
    # window + shelves
    rr(d,[sx+55,sy+240+bounce,sx+sw-55,sy+sh-110+bounce],28,fill=(255,251,235))
    cols=[(13,148,136),GOLD,EM,(124,58,237),(219,39,119),(37,99,235)]
    labels=["FABRIC","SHOES","BAGS","CREAM","WIGS","OIL","RICE","SOAP","TEA"]
    for row in range(3):
        base=sy+430+row*150+bounce
        for col in range(3):
            idx=row*3+col; x=sx+95+col*225; hh=78+((idx*37)%36)
            if si==5 and idx==0: hh=int(hh*0.45)
            rr(d,[x,base-hh,x+185,base],14,fill=cols[idx%6])
            tw=d.textlength(labels[idx],font=f(B,25)); d.text((x+(185-tw)/2,base-hh+22),labels[idx],font=f(B,25),fill=WHITE)
        d.rectangle([sx+80,base+4,sx+sw-80,base+14],fill=(146,64,14))
    # shutter for scene 1 (opening) and scene 7 (closing)
    if si==1:
        sh_h=int(520*(1-p)); 
        if sh_h>0:
            for yy in range(sy+240+bounce,sy+240+bounce+sh_h,34): d.rectangle([sx+55,yy,sx+sw-55,min(yy+18,sy+240+bounce+sh_h)],fill=(51,65,85))
    if si==7:
        sh_h=int(300*p)
        for yy in range(int(sy+240+bounce),int(sy+240+bounce+sh_h),34): d.rectangle([sx+55,yy,sx+sw-55,min(yy+18,sy+240+bounce+sh_h)],fill=(51,65,85))
    # profit bars scene 7/8
    if si>=7:
        for i,hh in enumerate([90,150,120,210,290]):
            x=240+i*125; hgt=int(hh*p)
            rr(d,[x,1460-hgt,x+82,1460],16,fill=VIV if i<4 else GOLD)
    # chip
    cw=d.textlength(chip,font=f(B,36))+64; cx=(W-cw)/2
    rr(d,[cx,1610,cx+cw,1696],43,fill=EM if si!=4 else GOLD)
    d.text((540-d.textlength(chip,font=f(B,36))/2,1632),chip,font=f(B,36),fill=WHITE if si!=4 else (69,26,3))
    # caption bar
    caps=["Full shop, but where is the profit?","Shutter up. Biyani is open.","First WhatsApp sale lands.","Invoice sent. Clear total.","Part-payment tracked. Balance clear.","Stock counted down.","Expenses recorded, not forgotten.","Day close. Profit clear!","Start free. Biyani by NaajihBiz."]
    rr(d,[70,1760,W-70,1864],30,fill=(15,23,42,235))
    text(d,(540,1788),caps[si],f(B,36),WHITE,maxw=880,anchor_x='c')
    # progress dots
    for i in range(len(scenes)):
        x=540-(len(scenes)-1)*26+i*52; d.ellipse([x-9,720,x+9,738],fill=EM if i==si else (203,213,225))
    proc.stdin.write(img.tobytes())
proc.stdin.close(); proc.wait()
print("done",total,"frames")
