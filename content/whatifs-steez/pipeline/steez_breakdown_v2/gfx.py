import numpy as np, subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1000,30
IB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IR='/usr/share/fonts/opentype/inter/Inter-Regular.otf'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F=lambda p,s: ImageFont.truetype(p,s)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
bg0=Image.new('RGB',(W,H),(14,16,20)); d0=ImageDraw.Draw(bg0)
for r in range(900,0,-30): c=int(14+30*(1-r/900)); d0.ellipse([W/2-r*1.6,H/2-r,W/2+r*1.6,H/2+r],fill=(c,c+4,c+12))
bg0=bg0.filter(ImageFilter.GaussianBlur(40))
def out(name,dur,draw):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'{name}_L.mp4'],stdin=subprocess.PIPE)
    for f in range(int(dur*FPS)):
        im=bg0.copy(); d=ImageDraw.Draw(im); draw(d,f/FPS,im)
        sm=im.resize((1700,885),Image.LANCZOS); o=bg0.copy(); o.paste(sm,((W-1700)//2,(H-885)//2)); p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(dur+1),f'{name}.wav'])
def card(d,x,y,w,h,fill,r=36,outline=None): d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill,outline=outline,width=4)
def ach(d,t,im):
    a=ease(t/0.35); x=W/2-640; y=380+(1-a)*260
    card(d,x,y,1280,240,(32,34,40),outline=(70,74,84))
    cx,cy=x+130,y+120; d.ellipse([cx-80,cy-80,cx+80,cy+80],fill=(255,255,255))
    d.polygon([(cx-38,cy-40),(cx+38,cy-40),(cx+28,cy+6),(cx-28,cy+6)],fill=(20,20,24)); d.rectangle([cx-8,cy+6,cx+8,cy+28],fill=(20,20,24)); d.rectangle([cx-30,cy+28,cx+30,cy+40],fill=(20,20,24))
    d.text((x+260,y+52),'ACHIEVEMENT UNLOCKED',font=F(IB,40),fill=(170,176,190))
    d.text((x+260,y+112),'T*** A** Drug Money',font=F(IB,72),fill='white')
    d.text((x+1110,y+128),'20G',font=F(IB,52),fill=(120,220,120))
def share(d,t,im):
    card(d,W/2-640,330,1280,340,(32,34,40),outline=(70,74,84))
    d.text((W/2-560,390),'Activity feed',font=F(IB,44),fill=(170,176,190))
    d.text((W/2-560,460),'Share achievements automatically',font=F(IB,62),fill='white')
    a=ease((t-0.3)/0.3); tx,ty=W/2+360,580
    d.rounded_rectangle([tx,ty,tx+200,ty+90],radius=45,fill=(int(60+(16)*a),int(60+140*a),int(66-10*a)))
    kx=tx+45+110*a; d.ellipse([kx-36,ty+9,kx+36,ty+81],fill='white')
    d.text((W/2-560,590),'AUTO-SHARED',font=F(IB,40),fill=(120,220,120))
def ban(d,t,im):
    a=ease(t/0.25); s=1.25-0.25*a
    w,h=1300*s,520*s; x,y=W/2-w/2,H/2-h/2
    card(d,x,y,w,h,(48,14,14),outline=(230,60,50))
    d.text((x+80*s,y+60*s),'ACCOUNT SUSPENDED',font=F(AN,int(120*s)),fill=(255,80,70))
    d.text((x+80*s,y+230*s),'Chat  ·  Messages  ·  Uploads',font=F(IB,int(56*s)),fill='white')
    d.text((x+80*s,y+340*s),'48 HOURS',font=F(AN,int(110*s)),fill='white')
def ps(d,t,im):
    for i,(lab,v,col) in enumerate([('XBOX','BANS',(255,80,70)),('PLAYSTATION','0 BANS',(120,220,120))]):
        a=ease((t-i*0.5)/0.3); x=330+i*660
        card(d,x,250+(1-a)*80,600,500,(32,34,40),outline=(70,74,84))
        d.text((x+60,300+(1-a)*80),lab,font=F(IB,60),fill=(170,176,190))
        d.text((x+60,420+(1-a)*80),'SAME TROPHY',font=F(IB,44),fill='white')
        d.text((x+60,520+(1-a)*80),v,font=F(AN,140),fill=col)
def fixed(d,t,im):
    card(d,W/2-640,330,1280,340,(18,40,26),outline=(90,200,110))
    a=ease(t/0.4); cx,cy=W/2-470,500
    d.ellipse([cx-90,cy-90,cx+90,cy+90],outline=(120,220,120),width=12)
    pts=[(cx-45,cy),(cx-12,cy+36),(cx+50,cy-40)]
    if a>0: d.line(pts[:2] if a<0.5 else pts,fill=(120,220,120),width=16)
    d.text((W/2-320,400),'MODERATION ERROR',font=F(IB,64),fill='white')
    d.text((W/2-320,500),'SUSPENSIONS REMOVED',font=F(AN,96),fill=(120,220,120))
J={'ach':(ach,3),'share':(share,3),'ban':(ban,3),'ps':(ps,3),'fixed':(fixed,3)}
for k in sys.argv[1:] or J: out('g_'+k,J[k][1],J[k][0])
