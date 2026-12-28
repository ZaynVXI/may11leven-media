import numpy as np, cv2, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
M=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',s)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
bg=cv2.imread('a/b13.png'); bg=cv2.resize(bg,(W,H)); bg=cv2.GaussianBlur(bg,(0,0),18); bg=cv2.convertScaleAbs(bg,alpha=0.35)
def window(d,x,y,w,h,title):
    d.rectangle([x+8,y+8,x+w+8,y+h+8],fill=(0,0,0))
    d.rectangle([x,y,x+w,y+h],fill=(212,208,200),outline=(255,255,255),width=3)
    for i in range(46): d.line([(x+3,y+3+i),(x+w-3,y+3+i)],fill=(int(10+i*1.2),int(36+i*1.5),int(106+i*2.2)))
    d.text((x+18,y+8),title,font=F(28,True),fill=(255,255,255))
    for k,c in enumerate(['_','□','×']): d.rectangle([x+w-150+k*46,y+8,x+w-112+k*46,y+40],fill=(212,208,200),outline=(80,80,80)); d.text((x+w-140+k*46,y+6),c,font=F(26,True),fill=(0,0,0))
def finish(img,t,z,fx,fy):
    fr=cv2.cvtColor(np.array(img),cv2.COLOR_RGB2BGR)
    sc=z; M2=np.float32([[sc,0,W/2-sc*fx],[0,sc,H/2-sc*fy]]); fr=cv2.warpAffine(fr,M2,(W,H),flags=cv2.INTER_CUBIC)
    glow=cv2.GaussianBlur(fr,(0,0),12); fr=cv2.addWeighted(fr,0.9,glow,0.35,0)
    fr[::4]=(fr[::4]*0.82).astype(np.uint8)
    fl=1+0.02*np.sin(t*40)+0.01*np.sin(t*13); fr=cv2.convertScaleAbs(fr,alpha=fl)
    return fr
def render(out,dur,draw,cam):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for f in range(int(dur*FPS)):
        t=f/FPS; img=Image.fromarray(cv2.cvtColor(bg,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(img); draw(d,t)
        z,fx,fy=cam(t); p.stdin.write(finish(img,t,z,fx,fy).tobytes())
    p.stdin.close(); p.wait()
def ring(d,box,prog,col=(230,40,40)):
    if prog<=0: return
    x0,y0,x1,y1=box; per=2*((x1-x0)+(y1-y0)); L=per*ease(prog/0.35)
    pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
    for a,b in zip(pts,pts[1:]):
        seg=abs(b[0]-a[0])+abs(b[1]-a[1])
        if L<=0: break
        r=min(1,L/seg); d.line([a,(a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r)],fill=col,width=8); L-=seg
# UI1: floppy listing, ghost row appears at tg
def ui1(dur,tg):
    X,Y,Wd,Hd=70,560,940,620
    def draw(d,t):
        window(d,X,Y,Wd,Hd,'3½ Floppy (A:)')
        d.rectangle([X+14,Y+60,X+Wd-14,Y+Hd-14],fill=(255,255,255),outline=(128,128,128),width=2)
        d.rectangle([X+16,Y+62,X+Wd-16,Y+108],fill=(212,208,200))
        for tx,xx in (('Name',30),('Size',560),('Type',720)): d.text((X+xx,Y+70),tx,font=F(28),fill=(0,0,0))
        a=ease(t/0.6)
        if a>0:
            d.rectangle([X+28,Y+130,X+64,Y+170],outline=(30,30,150),width=3); d.text((X+80,Y+130),'Test.A.rtf',font=F(32),fill=(0,0,0)); d.text((X+560,Y+130),'1 KB',font=F(32),fill=(0,0,0)); d.text((X+720,Y+130),'RTF',font=F(32),fill=(0,0,0))
        g=ease((t-tg)/1.2)
        if g>0:
            c=int(255-g*155)
            d.text((X+80,Y+210),'(deleted file)',font=F(32,True),fill=(255,c,c)); d.text((X+560,Y+210),'??',font=F(32),fill=(255,c,c)); d.text((X+720,Y+210),'DOC',font=F(32),fill=(255,c,c))
            d.rectangle([X+28,Y+210,X+64,Y+250],outline=(255,c,c),width=3)
            ring(d,(X+20,Y+196,X+Wd-30,Y+262),t-tg-0.4)
        cx=int(X+500+ease((t-tg-0.2)/1.0)*-200); cy=int(Y+400-ease((t-tg-0.2)/1.0)*170)
        d.polygon([(cx,cy),(cx,cy+44),(cx+12,cy+32),(cx+22,cy+54),(cx+30,cy+50),(cx+20,cy+30),(cx+36,cy+30)],fill=(255,255,255),outline=(0,0,0))
    cam=lambda t:(1.0+0.04*t/dur+0.2*ease((t-tg)/1.5),540-ease((t-tg)/1.5)*80,870-ease((t-tg)/1.5)*80)
    render('ui1.mp4',dur,draw,cam)
def ui2(dur,t1,t2,name='ui2.mp4',hold=False):
    X,Y,Wd,Hd=60,420,960,1020
    rows=[('Type:','Rich Text Format'),('Location:','A:\\'),('Contents:','Council agenda'),('Organisation:','Christ Lutheran Church'),('Last saved by:','Dennis')]
    def draw(d,t):
        tt=99 if hold else t
        window(d,X,Y,Wd,Hd,'Document Properties')
        d.rectangle([X+14,Y+60,X+Wd-14,Y+Hd-14],fill=(212,208,200))
        for i,(k,v) in enumerate(rows):
            yy=Y+110+i*150; d.text((X+40,yy),k,font=F(34),fill=(0,0,0))
            d.rectangle([X+40,yy+48,X+Wd-40,yy+112],fill=(255,255,255),outline=(128,128,128),width=2)
            st=[0.3,0.8,1.3,t1,t2][i]; n=int(max(0,(tt-st))*22) if i>=3 else (len(v) if tt>st else 0)
            d.text((X+56,yy+56),v[:n],font=M(40) if i>=3 else M(36),fill=(0,0,0) if i<3 else (150,0,0))
            if i>=3: ring(d,(X+30,yy+40,X+Wd-30,yy+120),tt-st-len(v)/22)
    def cam(t):
        tt=99 if hold else t
        a=ease((tt-t1)/1.2); b=ease((tt-t2)/1.0)
        return (1.0+0.18*a+0.12*b, 540-a*110, 930+a*(1000-930)+b*150)
    render(name,dur,draw,cam)
if __name__=='__main__':
    ui1(float(sys.argv[1]),float(sys.argv[2])); ui2(float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])); ui2(float(sys.argv[6]),0,0,'ui2_end.mp4',True)
