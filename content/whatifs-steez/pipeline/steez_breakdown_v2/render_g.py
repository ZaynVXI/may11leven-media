import sys, subprocess, numpy as np, cv2, cairocffi as cairo, json
plat=sys.argv[1]; tt=plat=='tt'
FPS=30; W,H=1080,1920; PW,PH,PY=1080,900,520
# (vo_t0, a, b, z0, z1, fx, fy, ring)  ring=(cx,cy,r,appear_vo_t) ; a==b -> freeze
L,T='../launch_L.mp4','../t2_L.mp4'
GA,GS,GB,GP,GF='g_ach_L.mp4','g_share_L.mp4','g_ban_L.mp4','g_ps_L.mp4','g_fixed_L.mp4'
S=[]
if tt: S+=[(0.0,T,50.0,50.0,1.3,1.5,0.5,0.4,None),(1.6,L,72.0,73.0,1.0,1.15,0.5,0.45,None)]
else:  S+=[(0.0,L,72.0,73.0,1.0,1.15,0.5,0.45,None),(1.6,T,50.0,51.5,1.0,1.15,0.55,0.4,None)]
S+=[(2.44,L,46.0,47.5,1.0,1.12,0.5,0.5,None),(4.16,L,61.0,62.5,1.0,1.12,0.5,0.45,None),
(5.4,GA,0.0,2.9,1.0,1.06,0.5,0.5,None),(8.48,GS,0.0,1.9,1.0,1.06,0.5,0.5,None),
(10.48,T,118.0,119.2,1.0,1.15,0.45,0.45,None),(11.6,T,124.0,125.0,1.0,1.12,0.4,0.45,None),
(12.72,GB,0.0,2.9,1.0,1.05,0.5,0.5,None),(16.16,T,30.0,31.5,1.0,1.15,0.6,0.4,None),
(17.92,GP,0.0,2.7,1.0,1.04,0.5,0.5,None),(20.72,GF,0.0,2.9,1.0,1.05,0.5,0.5,None),
(23.92,T,140.0,141.4,1.0,1.15,0.45,0.5,None),(25.44,L,66.2,67.4,1.0,1.12,0.5,0.45,None),
(26.4,L,40.2,41.8,1.0,1.18,0.43,0.35,None)]
VOL=29.04; END=VOL+1.4 if not tt else VOL+1.9
starts=[s[0] for s in S]+[END]
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def frames_of(f,a,b):
    if a==b: b=a+0.05
    SH=562 if ('_L' in f) else 608
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+0.1),'-i',f,'-vf','scale=1080:%d,setsar=1'%SH,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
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
    st,f,a,b,z0,z1,fx,fy,ring=s; d=starts[i+1]-st; n=int(round((starts[i+1])*FPS))-int(round(st*FPS))
    fr=frames_of(f,a,b); nf=len(fr); SH=fr.shape[1]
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
out.stdin.close(); out.wait(); json.dump({'F':[s[1] for s in S],'starts':starts,'S':[[x if not isinstance(x,tuple) else list(x) for i,x in enumerate(s) if i!=1] for s in S]},open(f'shots_{plat}.json','w'))
print('done',plat)
