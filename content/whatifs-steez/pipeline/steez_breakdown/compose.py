import json,subprocess,sys,numpy as np,soundfile as sf
plat=sys.argv[1]; up=plat=='yt'; tt=plat=='tt'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
J=json.load(open(f'shots_{plat}.json')); S=J['S']; starts=J['starts']; END=starts[-1]
SR=44100; n=int((END+0.3)*SR); mix=np.zeros(n)
vo,_=sf.read('vo.wav'); tr,_=sf.read('../tr44.wav')
def put(y,at,db):
    i=int(at*SR); y=y[:max(0,n-i)]; mix[i:i+len(y)]+=y*10**(db/20)
put(vo,0,0)
for i,s in enumerate(S):
    st,a,b=s[0],s[1],s[2]; en=starts[i+1]
    if a==b: continue
    seg=tr[int(a*SR):int(b*SR)]; L=int((en-st)*SR)
    idx=np.linspace(0,len(seg)-1,L).astype(int) if abs(len(seg)-L)>L*0.15 else np.arange(min(L,len(seg)))
    seg=seg[idx].copy(); m=int(.03*SR); seg[:m]*=np.linspace(0,1,m); seg[-m:]*=np.linspace(1,0,m)
    put(seg,st,-12 if i in (0,len(S)-1) else -20)
rng=np.random.default_rng(5)
def whoosh(dur=0.32):
    k=int(dur*SR); t=np.arange(k)/SR; x=np.convolve(rng.standard_normal(k),np.ones(40)/40,'same')
    return x*np.sin(np.pi*t/dur)**2*0.6
def pop():
    k=int(0.12*SR); t=np.arange(k)/SR; f=900*np.exp(-t*18)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*0.5
def boom():
    k=int(1.2*SR); t=np.arange(k)/SR; return np.sin(2*np.pi*(48*t-8*t*t))*np.exp(-t*3.2)*0.9
put(boom(),0,-6)
for i,s in enumerate(S[1:],1):
    if i%2==0 or s[0] in (8.4,13.92,20.44,24.56,26.4,28.0,31.72,40.72): put(whoosh(),s[0]-0.15,-17)
for s in S:
    r=s[7]
    if r and r[3]>=0: put(pop(),r[3],-10)
mix/=max(1,np.abs(mix).max()/0.95); sf.write(f'mix_{plat}.wav',mix,SR)
# captions
VW=json.load(open('vo_words.json'))
cap=[[w[0],w[1],0] for w in VW]
for j in range(len(cap)): cap[j][2]=cap[j+1][1] if j+1<len(cap) else VW[-1][2]+0.3
def ts(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ch=3 if up else 2; ev=[]
# break groups at sentence ends
groups=[];g=[]
for w in cap:
    g.append(w)
    if len(g)>=ch or w[0][-1] in '.?,': groups.append(g); g=[]
if g: groups.append(g)
for gi,g in enumerate(groups):
    gend=min(groups[gi+1][0][1] if gi+1<len(groups) else g[-1][2],g[-1][2]+0.35)
    for wi,w in enumerate(g):
        s0=w[1]; e0=g[wi+1][1] if wi+1<len(g) else gend
        ws=[x[0].replace('...','') for x in g]
        ws=[x.upper() for x in ws] if up else [x.lower().strip('.,?') for x in ws]
        if up: txt=' '.join(('{\\c&H2AD8FF&\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)}'+x+'{\\c&HFFFFFF&\\fscx100\\fscy100}') if k==wi else x for k,x in enumerate(ws))
        else: txt=' '.join(x if k<=wi else '{\\alpha&H80&}'+x+'{\\alpha&H00&}' for k,x in enumerate(ws))
        pre='{\\fscx108\\fscy108\\t(0,80,\\fscx100\\fscy100)}' if (wi==0 and not up) else ''
        ev.append(f"Dialogue: 0,{ts(s0)},{ts(e0)},C,,0,0,0,,{pre}{txt}")
sty=("Style: C,Montserrat,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,7,3,8,50,50,1490,1" if up else
     "Style: C,Inter,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H30000000,-1,0,0,0,100,100,0,0,3,18,0,8,50,50,1490,1")
open(f'{plat}.ass','w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"+sty+"\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+'\n'.join(ev)+'\n')
# top labels: (a,b,big,small)
hook={'yt':("NOBODY NOTICED","THE BACKPACK GUY"),'tt':("watch the backpack","38m views. nobody noticed."),'ig':("the zelda movie","hid this in plain sight")}[plat]
L=[(0,4.24,hook[0],hook[1]),(4.24,7.12,"",""),(8.4,13.92,"NOT HYRULE","NEW ZEALAND"),(13.92,16.96,"THE BLOOD MOON","BREATH OF THE WILD"),
(20.44,22.32,"THE TRIFORCE",""),(22.32,23.04,"WISDOM",""),(23.04,23.8,"POWER",""),(23.8,24.56,"COURAGE",""),
(24.56,26.4,"A GORON",""),(26.4,28.0,"A RITO",""),(28.0,31.72,"ZORA'S DOMAIN?",""),(31.72,37.48,"BEEDLE","THE TRAVELLING MERCHANT"),
(37.48,40.72,"SIMON HELBERG","THE BIG BANG THEORY"),(40.72,END,"APRIL 30, 2027","WHICH ONE DID YOU CATCH FIRST?")]
vf=[]
def tf(name,t): open(name,'w').write(t); return name
for k,(a,b,big,sm) in enumerate(L):
    if not big: continue
    if not up: big,sm=big.lower(),sm.lower()
    yy=lambda base: f"{base}+24*max(0\\,1-(t-{a})/0.16)"
    al=f"min(1\\,(t-{a})/0.12)"
    hk=(k==0)
    fs=(118 if up else 104) if hk else (112 if len(big)<12 else 92)
    col='white' if hk else '0xFFD02A'
    vf.append(f"drawtext=fontfile={AN}:textfile={tf(f'b_{plat}_{k}.txt',big)}:fontsize={fs}:fontcolor={col}:borderw=4:bordercolor=black@0.5:x=(w-tw)/2:y='{yy(250 if sm else 300)}':alpha='{al}':enable='between(t,{a},{b})'")
    if sm: vf.append(f"drawtext=fontfile={AN}:textfile={tf(f's_{plat}_{k}.txt',sm)}:fontsize={78 if hk else 58}:fontcolor={'0xFFD02A' if hk else 'white'}:borderw=3:bordercolor=black@0.5:x=(w-tw)/2:y='{yy(390)}':alpha='{al}':enable='between(t,{a},{b})'")
vf.append(f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:textfile={tf('cr.txt','Footage: official trailer, Sony Pictures / Nintendo')}:fontsize=24:fontcolor=white@0.5:x=(w-tw)/2:y=1860")
out=f"Steez_Zelda_Backpack_{ {'yt':'YouTube','ig':'Instagram','tt':'TikTok'}[plat] }.mp4"
grade='eq=contrast=1.04:saturation=1.08' if up else ('eq=contrast=1.08:saturation=1.18' if tt else 'eq=contrast=1.05:saturation=1.12:gamma=0.98')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'pic_{"tt" if tt else "yt"}.mp4','-i',f'mix_{plat}.wav','-vf',grade+','+','.join(vf)+f",ass={plat}.ass:fontsdir=/usr/share/fonts",
 '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-af','loudnorm=I=-13:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',out],check=True)
print(out)
