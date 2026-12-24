import subprocess,numpy as np,json,pyloudnorm as pyln
SR=48000;DUR=28.0;N=int(SR*DUR)
def load(f,ss=0,t=None):
    a=['ffmpeg','-v','error','-ss',str(ss),'-i',f]+(['-t',str(t)] if t else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
out=np.zeros((N,2),np.float32)
def put(x,t,g):
    i=int(t*SR);j=min(N,i+len(x));out[i:j]+=x[:j-i]*g
bed=load('snd/bed_entebbe.mp3',92,DUR)[:N]
env=np.ones(len(bed));fi=int(1.5*SR);env[:fi]=np.linspace(0,1,fi);fo0=int(24.6*SR);env[fo0:]=np.linspace(1,.0,len(env)-fo0)
put(bed*env[:,None],0,.55)
tick=load('snd/tick_pencil.mp3')
for t in [.9,1.4,1.9,2.4,2.9,3.4]: put(tick,t-.01,.9)
put(load('snd/thump.mp3'),3.9,.35)
T=json.load(open('timing.json'));R0,R1=T['road']
e=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
ts=np.linspace(0,1,20001)
for f in T['farm'][1:]:
    k=ts[np.argmin([abs(e(x)-f) for x in ts[::10]])*10]; put(tick,R0+k*(R1-R0),.45)
put(tick,R1,.5)
st=load('snd/stamp_rubber.mp3',3.2,.6); put(st,17.6-.113,1.0)
lim=10**(-3.0/20); meter=pyln.Meter(SR); raw=out.copy(); lufs=meter.integrated_loudness(raw)
def limit(x):
    a=np.abs(x).max(1); need=np.minimum(1,lim/np.maximum(a,1e-9))
    w=int(.004*SR); need=np.minimum.accumulate(np.r_[need[w:],np.ones(w)][::-1])[::-1] if False else np.array([need[i:i+w].min() for i in range(0,len(need),w) for _ in range(w)])[:len(need)]
    g=np.empty_like(need); cur=1.0; rel=np.exp(-1/(0.08*SR))
    for i,v in enumerate(need):
        cur=v if v<cur else cur*rel+v*(1-rel); g[i]=cur
    return x*g[:,None]
gain=10**((-14-lufs)/20)
for _ in range(6):
    out=limit(raw*gain); L=meter.integrated_loudness(out); gain*=10**((-14-L)/20)
out=limit(raw*gain)
print('lufs before',round(lufs,1),'after',round(pyln.Meter(SR).integrated_loudness(out),1),'peak dBFS',round(20*np.log10(np.abs(out).max()),2))
out.astype(np.float32).tofile('mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','mix.f32','reel_sound.wav'])
