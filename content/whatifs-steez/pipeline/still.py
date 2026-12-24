# render a still with depth parallax + particles: still.py img out dur mode particle [zoom]
import numpy as np, cv2, sys, subprocess
img,out,dur,mode,part=sys.argv[1:6]; dur=float(dur); z0=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
W,H,FPS=1080,1920,30
im=cv2.imread(img); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
d=np.load(img.replace('.png','_d.npy')); d=cv2.GaussianBlur(cv2.resize(d,(W,H)),(0,0),14)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); cx,cy=W/2,H*0.5
rng=np.random.default_rng(abs(hash(img))%999); N=160
P=np.c_[rng.uniform(0,W,N),rng.uniform(0,H,N),rng.uniform(0.25,1,N)]
col={'snow':(240,240,240),'dust':(170,200,230),'ember':(80,170,255),'none':None}[part]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
n=max(2,int(round(dur*FPS)))
for f in range(n):
    t=f/(n-1); e=t*t*(3-2*t)
    if mode=='push': s=z0*(1.05+0.12*e*(0.35+d)); dx=0; dy=-24*e*d
    elif mode=='pull': s=z0*(1.17-0.12*e*(0.35+d)); dx=0; dy=24*e*d
    elif mode=='left': s=z0*1.10; dx=(e-0.5)*110*(d-0.3); dy=0
    else: s=z0*1.10; dx=-(e-0.5)*110*(d-0.3); dy=0
    mx=(cx+(xx-cx)/s-dx).astype(np.float32); my=(cy+(yy-cy)/s-dy).astype(np.float32)
    fr=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if col:
        ov=np.zeros((H//2,W//2,3),np.uint8)
        for (x,y,zz) in P:
            sp={'snow':(0.9,3.0),'dust':(0.25,0.35),'ember':(0.3,-1.6)}[part]
            px=int(((x+f*sp[0]*zz*6)%W)/2); py=int(((y+f*sp[1]*zz)%H)/2)
            cv2.circle(ov,(px,py),max(1,int(2*zz)),col,-1,cv2.LINE_AA)
        ov=cv2.resize(cv2.GaussianBlur(ov,(0,0),0.8),(W,H))
        fr=cv2.add(fr,(ov*0.6).astype(np.uint8))
    fl=1+0.018*np.sin(f*0.7)+0.01*np.sin(f*2.1)
    p.stdin.write(cv2.convertScaleAbs(fr,alpha=fl).tobytes())
p.stdin.close(); p.wait()
