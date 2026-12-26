import json, subprocess, sys, os, numpy as np, soundfile as sf, librosa
plat=sys.argv[1]; up=plat=='yt'; ig=plat=='ig'; PF=1.0 if up else 1.25
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def run(*a): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
W=json.load(open('w.json'))
NX=[17.26,40.68,44.06,107.18,136.64,142.96]; DUR=[.7,.5,.4,.8,.5,.7]
PA=[]
for nx,du in zip(NX,DUR):
    i=min(range(len(W)),key=lambda k:abs(W[k][1]-nx)); PA.append(((W[i-1][2]+W[i][1])/2,du*PF))
PD=dict(PA)
def tm(t): return t+sum(b for a,b in PA if a<t-1e-6)
VOL=144.56; TAIL=2.0 if up else 2.6; END=tm(VOL)+TAIL
S=[(0.0,'v',('k_disk.mp4',0.0)),(4.64,'i',('b01','push','dust',1.0,'crt')),(7.94,'i',('b05','push','dust',1.0,'lamp')),(12.92,'i',('b10','right','none',1.0,'lamp')),
(15.14,'i',('b02','push','none',1.0,'lamp')),(17.26,'i',('b02','pull','none',1.2,'lamp')),(19.02,'i',('b03','push','dust')),
(23.82,'v',('l_candles.mp4',0.0)),(30.3,'i',('b04','left','ember',1.1,'candle')),(36.6,'i',('b04','push','ember',1.25,'candle')),
(44.06,'i',('b05','pull','dust',1.15,'lamp')),(47.46,'v',('l_snow.mp4',0.0)),(50.92,'i',('b07','push','dust',1.0,'crt')),(56.7,'i',('b08','push','none',1.0,'flash')),
(64.32,'i',('b09','push','dust')),(71.82,'i',('b11','right','dust',1.0,'crt')),(78.94,'i',('b02','push','none',1.25,'lamp')),(83.1,'i',('b10','push','none',1.0,'lamp')),
(88.36,'v',('k_insert.mp4',0.0)),(90.82,'u','ui1.mp4'),(96.92,'u','ui2.mp4'),(108.14,'i',('b12','push','snow')),(110.54,'i',('b13','push','none',1.0,'crt')),
(117.78,'i',('b14','push','dust',1.0,'helix')),(127.82,'i',('b15','push','snow',1.0,'police')),(132.24,'i',('b16','push','dust')),(136.64,'i',('b02','pull','none',1.15,'lamp')),(140.54,'u','ui2_end.mp4')]
os.makedirs(f'seg_{plat}',exist_ok=True); segs=[]
for i,(a,k,arg) in enumerate(S):
    st=tm(a) if i else 0.0; en=tm(S[i+1][0]) if i+1<len(S) else END; d=round(en-st,3); o=f'seg_{plat}/s{i:02d}.mp4'
    if os.path.exists(o) and os.path.getsize(o)>1000: segs.append(o); continue
    if k=='v':
        f,t0=arg; L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout); sl=max(1.0,d/(L-t0-0.05))
        run('-ss',str(t0),'-i',f,'-vf',f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts={sl:.4f}*PTS,fps=30,trim=duration={d},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=4",
            '-t',str(d),'-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o)
    elif k=='u':
        run('-i',arg,'-vf','fps=30,tpad=stop_mode=clone:stop_duration=4','-t',str(d),'-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o)
    else:
        nm,mode,part=arg[:3]; z=str(arg[3]) if len(arg)>3 else '1.0'; fx=arg[4] if len(arg)>4 else ''
        subprocess.run(['python3','still.py',f'a/{nm}.png',o,str(d),mode,part,z,fx],check=True)
    segs.append(o)
open(f'{plat}_list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
SR=44100; vo=librosa.load('vo.wav',sr=SR,mono=True)[0]; n=int((END+1)*SR); mix=np.zeros(n)
cuts=[0.0]+[a for a,b in PA]+[VOL]
for j in range(len(cuts)-1):
    a,b=cuts[j],cuts[j+1]; seg=vo[int(a*SR):int(b*SR)]; o=int((tm(a)+(PD.get(a,0) if j else 0))*SR); mix[o:o+len(seg)]+=seg[:max(0,n-o)]
t=np.arange(n)/SR; env=np.minimum(1,t/2)*np.minimum(1,(END+1-t)/3)
bed=(0.5*np.sin(2*np.pi*55*t)+0.3*np.sin(2*np.pi*82.4*t+0.4*np.sin(2*np.pi*0.06*t))+0.16*np.sin(2*np.pi*130.8*t)*(0.6+0.4*np.sin(2*np.pi*0.11*t)))
ten=np.zeros(n); ten[int(tm(88.3)*SR):int(tm(108.2)*SR)]=1; ten=np.convolve(ten,np.ones(2*SR)/(2*SR),'same')
mix+=env*bed*10**(-27/20)*(1+0.7*ten)
rng=np.random.default_rng(11); noise=rng.standard_normal(n)
room=np.convolve(noise,np.ones(300)/300,'same'); mix+=room*10**(-24/20)*0.5
k=int(2.4*SR); tt=np.arange(k)/SR
boom=np.convolve(rng.standard_normal(k),np.ones(700)/700,'same')*np.exp(-tt*1.4)*5+0.6*np.sin(2*np.pi*(30+28*np.exp(-tt*5))*tt)*np.exp(-tt*1.8)
def at(x,c,db): i=int(x*SR); j=min(n,i+len(c)); mix[i:j]+=c[:j-i]*10**(db/20)
for x,db in [(0.2,-14),(tm(17.4),-10),(tm(107.3),-6),(tm(131.0),-12),(tm(143.0),-9)]: at(x,boom,db)
kc=int(0.08*SR); click=np.diff(rng.standard_normal(kc+1))*np.exp(-np.arange(kc)/SR*90)
for x in [3.6,tm(89.6),tm(89.75)]: at(x,click,-8)
ks=int(0.5*SR); rus=np.convolve(rng.standard_normal(ks),np.ones(20)/20,'same')*np.sin(np.pi*np.arange(ks)/ks)**2
for x in [tm(15.0),tm(78.9),tm(136.6)]: at(x,rus,-16)
kb=int(0.12*SR); beep=np.sin(2*np.pi*1200*np.arange(kb)/SR)*np.exp(-np.arange(kb)/SR*20)*0.4
for x in [tm(94.9),tm(104.2),tm(107.3)]: at(x,beep,-14)
mix/=max(1,np.abs(mix).max()/0.95); sf.write(f'{plat}_mix.wav',mix,SR)
fix={'Catherine':'Kathryn','Maureen':'Marine','Wegerly,':'Wegerle,','Landware':'Landwehr','okay.':'OK.','neighbor,':'neighbour,'}
W2=[[fix.get(w,w),tm(s0),tm(e0)] for w,s0,e0 in W]
def ts(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ch=3 if up else 2; groups=[];g=[]
for w in W2:
    g.append(w)
    if len(g)>=ch or w[0][-1] in '.?,': groups.append(g); g=[]
if g: groups.append(g)
ev=[]
for gi,g in enumerate(groups):
    gend=min(groups[gi+1][0][1] if gi+1<len(groups) else g[-1][2]+0.4,g[-1][2]+0.5)
    for wi,w in enumerate(g):
        s0=w[1]; e0=g[wi+1][1] if wi+1<len(g) else gend
        ws=[x[0] for x in g]; ws=[x.upper() for x in ws] if up else [x.lower().strip('.,?:"') for x in ws]
        txt=' '.join(('{\\c&H00D6FF&\\fscx110\\fscy110\\t(0,90,\\fscx100\\fscy100)}'+x+'{\\c&HFFFFFF&\\fscx100\\fscy100}') if k2==wi else x for k2,x in enumerate(ws)) if up else ' '.join(x if k2<=wi else '{\\alpha&H70&}'+x+'{\\alpha&H00&}' for k2,x in enumerate(ws))
        ev.append(f"Dialogue: 0,{ts(s0)},{ts(e0)},C,,0,0,0,,{txt}")
sty=("Style: C,Montserrat,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,7,2,2,60,60,520,1" if up else
     "Style: C,Inter,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H55000000,-1,0,0,0,100,100,0,0,3,16,0,2,60,60,660,1")
open(f'{plat}.ass','w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"+sty+"\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+'\n'.join(ev)+'\n')
h1,h2=("THIS DISK","NAMED A KILLER") if up else (("one deleted file.","one first name.") if ig else ("he asked police if this could be traced.","they lied."))
open(f'h1_{plat}.txt','w').write(h1); open(f'h2_{plat}.txt','w').write(h2)
vf=[f"drawtext=fontfile={AN}:textfile=h1_{plat}.txt:fontsize={150 if up else (100 if ig else 62)}:fontcolor=white:x=(w-tw)/2:y=250:borderw=8:bordercolor=black:enable='lt(t,4.5)'",
    f"drawtext=fontfile={AN}:textfile=h2_{plat}.txt:fontsize={120 if up else (96 if ig else 110)}:fontcolor=0xF4B848:x=(w-tw)/2:y={420 if up else 350}:borderw=8:bordercolor=black:enable='between(t,{0.0 if up else 1.2},4.5)'"]
names=[('JOSEPH & JULIE OTERO',28.16),('JOSEPHINE & JOSEPH OTERO',30.3),('KATHRYN BRIGHT',32.98),('SHIRLEY VIAN',34.08),('NANCY FOX',35.38),('MARINE HEDGE',36.64),('VICKI WEGERLE',37.94),('DOLORES DAVIS',39.16)]
LB=[(4.64,7.9,'WICHITA, KANSAS - FEB 16, 2005',0),(17.26,19.0,'IT WAS NOT OK',1),(19.02,23.8,'1974 - 1991',0),(47.46,50.9,'13 YEARS SILENT',0),(50.92,53.4,'2004',1),(56.7,60.6,'LT. KEN LANDWEHR',0),
(124.2,127.8,'DNA MATCH',1),(127.82,132.2,'ARRESTED - FEB 25, 2005',0),(133.28,136.6,'10 LIFE SENTENCES',0)]
for j,(nm,a) in enumerate(names):
    b=names[j+1][1] if j+1<len(names) else 40.6
    LB.append((a,b,nm,0))
for k2,(a,b,txt,big) in enumerate(LB):
    if not up: txt=txt.lower()
    fn=f'lb_{plat}_{k2}.txt'; open(fn,'w').write(txt)
    ya=f"{760 if big else 300}+16*max(0\\,1-(t-{tm(a):.2f})/0.2)"
    vf.append(f"drawtext=fontfile={AN}:textfile={fn}:fontsize={170 if big else 70}:fontcolor={'0xF4B848' if big else 'white'}:x=(w-tw)/2:y='{ya}':borderw={10 if big else 6}:bordercolor=black:alpha='min(1\\,(t-{tm(a):.2f})/0.2)':enable='between(t,{tm(a):.2f},{tm(b):.2f})'")
e1='SUBSCRIBE FOR THE NEXT STORY' if up else ('would you have caught it?' if ig else 'genius policing or pure luck?'); open(f'end_{plat}.txt','w').write(e1)
vf.append(f"drawtext=fontfile={AN}:textfile=end_{plat}.txt:fontsize={64 if up else 76}:fontcolor={'white' if up else '0xF4B848'}:x=(w-tw)/2:y=1560:borderw=6:bordercolor=black:enable='gte(t,{tm(VOL)+0.2:.2f})'")
out=f"WhatIFs_BTK_Floppy_{'YouTube' if up else ('Instagram' if ig else 'TikTok')}.mp4"
run('-f','concat','-safe','0','-i',f'{plat}_list.txt','-i',f'{plat}_mix.wav','-vf',','.join(vf)+f",ass={plat}.ass:fontsdir=/usr/share/fonts",
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-af','loudnorm=I=-13:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','44100','-t',str(END),'-movflags','+faststart',out)
print(out,END)
