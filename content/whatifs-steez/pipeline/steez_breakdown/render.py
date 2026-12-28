import sys, subprocess, numpy as np, cv2, cairocffi as cairo, json
plat=sys.argv[1]; tt=plat=='tt'
SRC='../trailer.mp4'; FPS=30; W,H=1080,1920; PW,PH,PY=1080,900,520; SH=452
VOL=43.44; END=VOL+1.2
# (vo_t0, a, b, z0, z1, fx, fy, ring)  ring=(cx,cy,r,appear_vo_t) ; a==b -> freeze
BEEDLE=(0.37,0.50,0.16)
S=[]
if tt: S+= [(0.0,98.3,98.3,1.5,1.6,0.37,0.5,(*BEEDLE,-1)),(2.0,12.0,13.6,1.0,1.12,0.5,0.45,None)]
else:  S+= [(0.0,12.0,14.0,1.0,1.15,0.5,0.45,None),(2.0,113.6,115.2,1.0,1.15,0.5,0.5,None)]
S+=[(4.24,97.8,98.78,1.0,1.55,0.37,0.5,(*BEEDLE,5.6)),
(7.12,64.6,66.0,1.15,1.0,0.5,0.45,None),
(8.4,71.3,72.9,1.0,1.18,0.45,0.5,None),
(10.44,72.95,74.55,1.05,1.2,0.5,0.5,None),
(11.52,27.8,29.4,1.0,1.15,0.5,0.5,None),
(13.92,32.0,35.0,1.0,1.7,0.76,0.2,(0.78,0.13,0.06,14.1)),
(16.96,116.0,116.6,1.1,1.25,0.5,0.5,None),
(17.8,117.3,118.0,1.0,1.2,0.5,0.4,None),(18.6,123.4,124.6,1.0,1.15,0.5,0.55,None),
(20.44,78.45,79.85,1.0,1.45,0.54,0.46,(0.54,0.45,0.17,21.25)),
(22.32,84.55,85.35,1.1,1.25,0.5,0.45,None),
(23.04,76.45,77.6,1.0,1.15,0.5,0.5,None),
(23.8,104.5,105.4,1.1,1.3,0.55,0.4,None),
(24.56,95.82,96.52,1.0,1.4,0.43,0.35,(0.43,0.33,0.13,24.75)),
(26.4,98.85,99.6,1.0,1.4,0.56,0.3,(0.56,0.37,0.14,26.6)),
(28.0,109.3,110.1,1.0,1.35,0.5,0.5,(0.5,0.53,0.09,28.5)),
(29.48,110.2,110.84,1.0,1.15,0.5,0.5,None),
(31.72,97.8,98.78,1.2,1.7,0.37,0.5,(*BEEDLE,32.44)),
(33.2,98.5,98.5,1.6,2.1,0.52,0.38,None),
(35.2,105.78,106.55,1.0,1.2,0.5,0.4,None),
(37.48,98.6,98.6,2.0,2.4,0.53,0.37,None),
(40.72,130.5,138.0,1.0,1.06,0.5,0.5,None)]
starts=[s[0] for s in S]+[END]
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def frames_of(a,b):
    if a==b: b=a+0.05
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+0.1),'-i',SRC,'-vf',f'crop=1080:{SH}:0:733','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,SH,1080,3)
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'pic_{plat}.mp4'],stdin=subprocess.PIPE)
RED=(1,0.17,0.17)
def draw_ring(img,px,py,r,prog):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    a=ease(prog/0.3); 
    if a<=0: return img
    rr=r*(1.15-0.15*a)
    for wdt,col in ((16,(0,0,0,0.55)),(9,(*RED,1))):
        c.set_line_width(wdt); c.set_source_rgba(*col); c.new_path()
        c.arc(px,py,rr,-np.pi/2,-np.pi/2+2*np.pi*a); c.stroke()
    b=ease((prog-0.25)/0.25)
    if b>0:
        ang=np.radians(-135 if px>300 else -45); ex,ey=px+np.cos(ang)*(rr+14),py+np.sin(ang)*(rr+14)
        L=110*b; sx,sy=ex+np.cos(ang)*L,ey+np.sin(ang)*L
        for wdt,col in ((16,(0,0,0,0.55)),(9,(*RED,1))):
            c.set_line_width(wdt); c.set_source_rgba(*col); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(sx,sy); c.line_to(ex,ey); c.stroke()
            hx,hy=np.cos(ang),np.sin(ang); 
            for s_ in (0.5,-0.5):
                c.move_to(ex,ey); c.line_to(ex+30*np.cos(ang+s_),ey+30*np.sin(ang+s_)); c.stroke()
    buf=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
    al=buf[...,3:4].astype(np.uint16); rgb=buf[...,[2,1,0]].astype(np.uint16)
    return ((img.astype(np.uint16)*(255-al)+rgb*255)//255).astype(np.uint8)  # premultiplied
vign=None
for i,s in enumerate(S):
    st,a,b,z0,z1,fx,fy,ring=s; d=starts[i+1]-st; n=int(round((starts[i+1])*FPS))-int(round(st*FPS))
    fr=frames_of(a,b); nf=len(fr)
    for k in range(n):
        u=k/max(1,n-1); t=st+k/FPS
        uu=u
        if ring and ring[3]>=0: uu=min(u,(ring[3]-st)/d)
        src=fr[0] if a==b else fr[min(nf-1,int(uu*(nf-1)))]
        z=z0+(z1-z0)*(0.5-0.5*np.cos(np.pi*u))
        z*=1+0.07*(1-ease(k/FPS/0.18))  # punch on cut
        sc=PH/SH*z; cw,ch=PW/sc,PH/sc
        cx=min(max(fx*1080,cw/2),1080-cw/2); cy=min(max(fy*SH,ch/2),SH-ch/2)
        M=np.float32([[sc,0,PW/2-sc*cx],[0,sc,PH/2-sc*cy]])
        fg=cv2.warpAffine(src,M,(PW,PH),flags=cv2.INTER_CUBIC)
        bl=cv2.GaussianBlur(fg,(0,0),1.1); fg=cv2.addWeighted(fg,1.3,bl,-0.3,0)
        sm=cv2.resize(src,(96,40),interpolation=cv2.INTER_AREA)[:,36:60]
        bg=cv2.GaussianBlur(cv2.resize(sm,(270,480)),(0,0),6); bg=cv2.resize(bg,(W,H))
        bg=cv2.convertScaleAbs(bg,alpha=0.42)
        bg[PY:PY+PH]=fg
        # soft fade edges of picture into bg
        for e in range(40):
            f=e/40; bg[PY+e]=cv2.addWeighted(bg[PY+e],f,bg[PY-1],1-f,0); bg[PY+PH-1-e]=cv2.addWeighted(bg[PY+PH-1-e],f,bg[PY+PH],1-f,0)
        if ring:
            rx,ry,rr,at=ring; prog=(t-at) if at>=0 else 1.0
            px=PW/2+sc*(rx*1080-cx); py=PY+PH/2+sc*(ry*SH-cy); rpx=rr*1080*sc/ (PH/SH*z) * (PH/SH) * z/ (PH/SH*z) * z  # keep simple below
            rpx=rr*1080*sc*0.5
            if prog>0: bg=draw_ring(bg,px,py,rpx,prog)
        out.stdin.write(bg.tobytes())
out.stdin.close(); out.wait(); json.dump({'starts':starts,'S':[list(map(lambda x: x if not isinstance(x,tuple) else list(x),s)) for s in S]},open(f'shots_{plat}.json','w'))
print('done',plat)
