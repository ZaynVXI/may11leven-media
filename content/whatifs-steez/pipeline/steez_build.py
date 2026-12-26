import json, subprocess, sys, numpy as np, soundfile as sf, librosa, os
plat=sys.argv[1]; up=plat=='yt'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def run(*a): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
A,B,C,D,E='s_7716593058271235342','s_7720669020256554254','s_7719731461963681037','s_7715653287764102431','s_7722342657892306189'
V="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
LB="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.2[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1"
# (file, src_t0, dur, filter, clipaudio_db)
SH=[('tga',22.1,3.7,LB,0),(A,0.0,2.2,V,-22),(B,0.5,3.0,V,-22),(C,2.0,2.5,V,-22),(D,4.0,2.5,V,-22),('tga',25.4,3.3,LB,-12),(E,3.0,1.3,V,-22),(A,8.0,2.8,V,-22),(C,14.0,4.5,V,-22)]
grade='eq=contrast=1.07:saturation=1.15' if not up else 'eq=contrast=1.03'
os.makedirs(f'seg_{plat}',exist_ok=True); parts=[]; tl=0; T=[]
for i,(f,t0,d,flt,db) in enumerate(SH):
    o=f'seg_{plat}/p{i}.mp4'
    run('-ss',str(t0),'-i',f+'.mp4','-filter_complex',f"[0:v]{flt},{grade},fps=30,trim=duration={d},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=3[v]",'-map','[v]','-t',str(d),'-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o)
    parts.append(o); T.append(tl); tl+=d
END=tl+0.35
open(f'{plat}_list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
SR=44100; n=int((END+0.5)*SR); mix=np.zeros(n)
def put(y,at,db=0):
    i=int(at*SR); y=y[:max(0,n-i)]; mix[i:i+len(y)]+=y*10**(db/20)
for i,(f,t0,d,flt,db) in enumerate(SH):
    y=librosa.load(f+'.wav',sr=SR,mono=True,offset=t0,duration=d)[0]; m=int(.04*SR)
    if len(y)>2*m: y[:m]*=np.linspace(0,1,m); y[-m:]*=np.linspace(1,0,m)
    put(y,T[i],db)
vo=librosa.load('vo.mp3',sr=SR,mono=True)[0]
VS=[(0.0,14.8,T[1]),(15.9,22.95,T[7])]
for a,b,at in VS: put(vo[int(a*SR):int(b*SR)],at)
mix/=max(1,np.abs(mix).max()/0.95); sf.write(f'{plat}_mix.wav',mix,SR)
VW=json.load(open('vo_words.json')); TW=json.load(open('tga_w.json'))
cap=[[w[0],w[1]-22.1,w[2]-22.1] for w in TW if 22.1<=w[1]<25.8]
cap=[[c[0].replace('iShowSpeed','IShowSpeed'),c[1],c[2]] for c in cap]
for a,b,at in VS:
    cap+= [[w['text'],at+w['start']-a,at+w['end']-a] for w in VW if a-0.01<=w['start']<b]
def ts(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ch=3 if up else 2; gs=[cap[i:i+ch] for i in range(0,len(cap),ch)]; ev=[]
for gi,g in enumerate(gs):
    gend=min(gs[gi+1][0][1] if gi+1<len(gs) else g[-1][2]+0.4,g[-1][2]+0.5)
    for wi,w in enumerate(g):
        s0=w[1]; e0=g[wi+1][1] if wi+1<len(g) else gend
        ws=[x[0] for x in g]; ws=[x.upper() if up else x.lower().strip('.,?:"!') for x in ws]
        txt=' '.join(('{\\c&H00D6FF&}'+x+'{\\c&HFFFFFF&}') if k==wi else x for k,x in enumerate(ws)) if up else ' '.join(x if k<=wi else '{\\alpha&H70&}'+x+'{\\alpha&H00&}' for k,x in enumerate(ws))
        ev.append(f"Dialogue: 0,{ts(s0)},{ts(e0)},C,,0,0,0,,{txt}")
sty=("Style: C,Montserrat,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,8,2,2,60,60,470,1" if up else
     "Style: C,Inter,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H55000000,-1,0,0,0,100,100,0,0,3,18,0,2,60,60,620,1")
open(f'{plat}.ass','w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"+sty+"\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+'\n'.join(ev)+'\n')
h1,h2=('3 AWARDS','IN 1 MONTH') if up else ("speed's 2026","was crazy")
open(f'h1_{plat}.txt','w').write(h1); open(f'h2_{plat}.txt','w').write(h2)
L=[('1/3  STREAMER OF THE YEAR','THE STREAMER AWARDS',T[3],T[4]),('2/3  STREAMER OF THE YEAR','ESPORTS AWARDS',T[4],T[5]),('3/3  CONTENT CREATOR OF THE YEAR','THE GAME AWARDS',T[5],T[6]),('WHO COMES CLOSE?','',T[8]+1.0,END)]
vf=[f"drawtext=fontfile={AN}:textfile=h1_{plat}.txt:fontsize={150 if up else 84}:fontcolor=white:x=(w-tw)/2:y=250:borderw=8:bordercolor=black:enable='lt(t,3.7)'",
    f"drawtext=fontfile={AN}:textfile=h2_{plat}.txt:fontsize={150 if up else 100}:fontcolor=0xF4B848:x=(w-tw)/2:y={410 if up else 360}:borderw=9:bordercolor=black:enable='lt(t,3.7)'"]
for k,(l1,l2,a,b) in enumerate(L):
    f1=f'l1_{plat}_{k}.txt'; open(f1,'w').write(l1)
    vf.append(f"drawtext=fontfile={AN}:textfile={f1}:fontsize=68:fontcolor=0xF4B848:x=(w-tw)/2:y=280:borderw=7:bordercolor=black:enable='between(t,{a:.2f},{b:.2f})'")
    if l2:
        f2=f'l2_{plat}_{k}.txt'; open(f2,'w').write(l2)
        vf.append(f"drawtext=fontfile={AN}:textfile={f2}:fontsize=56:fontcolor=white:x=(w-tw)/2:y=370:borderw=6:bordercolor=black:enable='between(t,{a:.2f},{b:.2f})'")
open('cr.txt','w').write('Clips: The Game Awards / IShowSpeed official TikToks')
vf.append("drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:textfile=cr.txt:fontsize=24:fontcolor=white@0.7:x=(w-tw)/2:y=h-70")
out=f"Steez_Speed_3Awards_{'YouTube' if up else 'Instagram'}.mp4"
run('-f','concat','-safe','0','-i',f'{plat}_list.txt','-i',f'{plat}_mix.wav','-vf',','.join(vf)+f",ass={plat}.ass:fontsdir=/usr/share/fonts",
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-ar','44100','-t',str(END),'-movflags','+faststart',out)
print(out,END)
