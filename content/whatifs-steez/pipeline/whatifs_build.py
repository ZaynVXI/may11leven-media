import json, subprocess, sys, os, numpy as np, soundfile as sf, librosa
plat=sys.argv[1]; PF=1.0 if plat=='yt' else 1.6; up=plat=='yt'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def run(*a): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
W=json.load(open('w.json'))
# pause before the word starting at these times: midpoint of gap
NX=[12.08,18.02,22.18,28.86,39.66,45.94,51.64,68.36,73.1,74.5,84.16,99.62,106.48,116.3,125.4,131.22,146.94,151.38,156.34]
DUR=[.4,.4,.6,.5,.5,.5,.6,.5,.4,.5,.4,.4,.4,.4,.7,.5,.5,.7,.8]
PA=[]
for nx,du in zip(NX,DUR):
    i=min(range(len(W)),key=lambda k:abs(W[k][1]-nx)); PA.append(((W[i-1][2]+W[i][1])/2,du*PF))
PD=dict(PA)
def tm(t): return t+sum(b for a,b in PA if a<t-1e-6)
VOL=160.29; TAIL=1.6 if up else 2.4; END=tm(VOL)+TAIL
S=[(0.0,'i',('a01','push','snow')),(5.5,'i',('a02','push','snow')),(12.0,'i',('a03','push','snow')),(18.0,'i',('a01','left','snow',1.2)),
(22.1,'i',('a04','push','none')),(28.7,'i',('a05','push','snow')),(34.6,'i',('a06','push','snow')),(42.85,'v',('k_tree.mp4',0.0)),
(47.9,'i',('a08','push','snow')),(51.5,'i',('a09','push','snow')),(55.0,'i',('a08','right','snow',1.2)),(59.6,'i',('a05','left','snow',1.2)),
(62.7,'i',('a09','pull','snow')),(68.2,'i',('a10','push','snow')),(72.9,'i',('a10','pull','snow',1.15)),(74.4,'i',('a11','push','snow')),
(80.4,'i',('a12','push','none')),(84.0,'i',('a13','push','none')),(90.0,'i',('a11','right','snow',1.2)),(94.0,'i',('a14','push','none')),
(96.4,'i',('a15','push','none')),(99.5,'i',('a16','push','snow')),(106.4,'i',('a04','pull','none')),(109.3,'v',('k_ball.mp4',0.0)),
(114.3,'i',('a17','push','snow')),(116.2,'i',('a11','pull','snow',1.1)),(120.5,'i',('a13','right','none',1.2)),(123.0,'i',('a03','pull','dust')),
(125.3,'i',('a01','right','ember',1.25)),(131.1,'i',('a18','push','dust')),(136.3,'i',('a18','pull','dust',1.2)),(139.5,'i',('a19','push','snow')),
(141.8,'i',('a02','pull','snow',1.15)),(146.8,'i',('a20','push','dust')),(151.2,'i',('a07','pull','snow')),(156.2,'i',('a19','pull','snow',1.15))]
os.makedirs(f'seg_{plat}',exist_ok=True); segs=[]
for i,(a,k,arg) in enumerate(S):
    st=tm(a) if i else 0.0; en=tm(S[i+1][0]) if i+1<len(S) else END; d=round(en-st,3); o=f'seg_{plat}/s{i:02d}.mp4'
    if k=='v':
        f,t0=arg; L=5.04; sl=max(1.0,d/(L-t0-0.05))
        run('-ss',str(t0),'-i',f,'-vf',f"scale=1080:1920,setsar=1,setpts={sl:.4f}*PTS,fps=30,trim=duration={d},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=3",
            '-t',str(d),'-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o)
    else:
        nm,mode,part=arg[:3]; z=str(arg[3]) if len(arg)>3 else '1.0'
        subprocess.run(['python3','still.py',f'a/{nm}.png',o,str(d),mode,part,z],check=True)
    segs.append(o)
open(f'{plat}_list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
SR=44100; vo=librosa.load('vo.wav',sr=SR,mono=True)[0]; n=int((END+1)*SR); mix=np.zeros(n)
cuts=[0.0]+[a for a,b in PA]+[VOL]
for j in range(len(cuts)-1):
    a,b=cuts[j],cuts[j+1]; seg=vo[int(a*SR):int(b*SR)]; o=int((tm(a)+(PD.get(a,0) if j else 0))*SR); mix[o:o+len(seg)]+=seg[:max(0,n-o)]
t=np.arange(n)/SR; env=np.minimum(1,t/3)*np.minimum(1,(END+1-t)/3)
# low warm drone (D minor-ish), swells on the truce section
bed=(0.5*np.sin(2*np.pi*73.4*t)+0.3*np.sin(2*np.pi*110*t+0.4*np.sin(2*np.pi*0.07*t))+0.18*np.sin(2*np.pi*146.8*t)*(0.6+0.4*np.sin(2*np.pi*0.15*t)))
warm=np.zeros(n); warm[int(tm(42.8)*SR):int(tm(123.0)*SR)]=1; warm=np.convolve(warm,np.ones(2*SR)/(2*SR),'same')
mix+=env*bed*10**(-28/20)*(1+0.6*warm)
rng=np.random.default_rng(7); noise=rng.standard_normal(n)
wind=np.convolve(noise,np.ones(400)/400,'same')*(0.7+0.3*np.sin(2*np.pi*0.05*t))
mix+=wind*10**(-14/20)*0.5
k=int(2.6*SR); tt=np.arange(k)/SR
boom=np.convolve(rng.standard_normal(k),np.ones(700)/700,'same')*np.exp(-tt*1.3)*5+0.6*np.sin(2*np.pi*(32+30*np.exp(-tt*5))*tt)*np.exp(-tt*1.8)
def at(x,c,db): i=int(x*SR); j=min(n,i+len(c)); mix[i:j]+=c[:j-i]*10**(db/20)
for x,db in [(0.3,-14),(2.6,-18),(tm(18.9),-15),(tm(125.6),-13),(tm(127.0),-16),(tm(129.9),-12),(tm(150.0),-18)]: at(x,boom,db)
mix/=max(1,np.abs(mix).max()/0.95); sf.write(f'{plat}_mix.wav',mix,SR)
fix={'24,':'24th,','piece':'peace','Carol':'carol','Carol,':'carol,','about.':'','kick':'kickabout.'}
W2=[]
for w,s0,e0 in W:
    w=w.replace(' ','')
    if w==',000': W2[-1][0]='100,000'; W2[-1][2]=e0; continue
    if w=='Carol' and W2 and W2[-1][0]=='Night.': pass
    w=fix.get(w,w) if not (w=='Carol' and not W2) else w
    if w=='': W2[-1][2]=e0; continue
    W2.append([w,s0,e0])
W2[[x[0] for x in W2].index('carol')][0]='Carol'
W2=[[x[0],tm(x[1]),tm(x[2])] for x in W2]
def ts(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ch=3 if up else 2
gs=[W2[i:i+ch] for i in range(0,len(W2),ch)]; ev=[]
for gi,g in enumerate(gs):
    gend=min(gs[gi+1][0][1] if gi+1<len(gs) else g[-1][2]+0.4,g[-1][2]+0.5)
    for wi,w in enumerate(g):
        s0=w[1]; e0=g[wi+1][1] if wi+1<len(g) else gend
        ws=[x[0] for x in g]; ws=[x.upper() if up else x.lower().strip('.,?:"') for x in ws]
        txt=' '.join(('{\\c&H00D6FF&}'+x+'{\\c&HFFFFFF&}') if k2==wi else x for k2,x in enumerate(ws)) if up else ' '.join(x if k2<=wi else '{\\alpha&H70&}'+x+'{\\alpha&H00&}' for k2,x in enumerate(ws))
        ev.append(f"Dialogue: 0,{ts(s0)},{ts(e0)},C,,0,0,0,,{txt}")
sty=("Style: C,Montserrat,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,7,2,2,60,60,520,1" if up else
     "Style: C,Inter,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H55000000,-1,0,0,0,100,100,0,0,3,16,0,2,60,60,660,1")
open(f'{plat}.ass','w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"+sty+"\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+'\n'.join(ev)+'\n')
h1,h2=("THE NIGHT","THE WAR STOPPED") if up else ("enemies stopped a war","for christmas...")
open(f'h1_{plat}.txt','w').write(h1); open(f'h2_{plat}.txt','w').write(h2)
vf=[f"drawtext=fontfile={AN}:textfile=h1_{plat}.txt:fontsize={150 if up else 80}:fontcolor={'white'}:x=(w-tw)/2:y=250:borderw=8:bordercolor=black:enable='lt(t,3.3)'",
    f"drawtext=fontfile={AN}:textfile=h2_{plat}.txt:fontsize={130 if up else 96}:fontcolor=0xF4B848:x=(w-tw)/2:y={420 if up else 360}:borderw=8:bordercolor=black:enable='lt(t,3.3)'"]
LB=[(3.0,5.4,'BELGIUM - WESTERN FRONT',0),(16.2,18.0,"NO MAN'S LAND",0),(42.9,45.8,'CHRISTMAS EVE, 1914',0),(116.3,120.4,'100,000 MEN',1),(146.9,150.9,'1914 - 1918',1)]
for k2,(a,b,txt,big) in enumerate(LB):
    fn=f'lb_{plat}_{k2}.txt'; open(fn,'w').write(txt)
    vf.append(f"drawtext=fontfile={AN}:textfile={fn}:fontsize={170 if big else 70}:fontcolor={'0xF4B848' if big else 'white'}:x=(w-tw)/2:y={760 if big else 300}:borderw={10 if big else 6}:bordercolor=black:enable='between(t,{tm(a):.2f},{tm(b):.2f})'")
out=f"WhatIFs_ChristmasTruce_{'YouTube' if up else 'TikTok'}.mp4"
run('-f','concat','-safe','0','-i',f'{plat}_list.txt','-i',f'{plat}_mix.wav','-vf',','.join(vf)+f",ass={plat}.ass:fontsdir=/usr/share/fonts",
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-af','loudnorm=I=-12.5:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','44100','-t',str(END),'-movflags','+faststart',out)
print(out,END)
