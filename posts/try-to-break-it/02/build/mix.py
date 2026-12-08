"""Real-sound mix for Try to break it No. 02 reel. CC0 Freesound recordings (credits in CREDITS.md): the series' piano
loop and an evening city bed, real keys, phone taps, a rubber stamp and paper, each on the frame the picture moves.
Target -14 LUFS, true peak <= -1.5 dBTP."""
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly
S="/home/claude/sfx/"; SR=48000; DUR=30.5; N=int(SR*DUR)
def ld(n):
    y,sr=sf.read(S+n+".wav"); y=y if y.ndim==1 else y.mean(1); return y if sr==SR else resample_poly(y,SR,sr)
def seg(y,a,b): return y[int(a*SR):int(b*SR)].copy()
mix=np.zeros(N)
def put(y,at,db=0.,fade=.004):
    y=y*10**(db/20); f=int(fade*SR)
    if len(y)>2*f: y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    i=int(at*SR); j=min(N,i+len(y)); mix[i:j]+=y[:j-i]
pia=ld("snd_piano"); bed=np.tile(pia,int(np.ceil(N/len(pia)))+1)[:N]
env=np.ones(N); env[:int(.6*SR)]=np.linspace(0,1,int(.6*SR)); env[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
mix+=bed*env*10**(-17/20)
city=ld("sfx_city"); city=seg(city,20,20+DUR); cenv=np.ones(N)*10**(-25/20); a,b=int(19.6*SR),int(22.6*SR); cenv[a:b]=10**(-15/20)
mix+=city[:N]*cenv
typ=ld("sfx_typing"); taps=[seg(typ,o-.01,o+.09) for o in (0.06,0.36,0.59,0.8,1.73,2.01)]
stp=ld("sfx_stamp"); stamps=[seg(stp,o-.02,o+.5) for o in (0.23,3.3,6.19,9.16)]
keys=ld("sfx_keys"); paper=ld("sfx_paper")
put(taps[0],.38,-6)                              # A: message lands
put(seg(keys,.1,2.2),2.62,-6,fade=.03)           # B: the key board
put(taps[1],5.62,-6); put(taps[2],6.2,-7)        # C: bubbles
put(stamps[0],7.3,-3)                            # C: refused
put(seg(paper,.2,1.1),9.22,-5,fade=.02)          # D: payslip
put(stamps[1],11.2,-3)                           # D: ignored
put(seg(paper,.25,1.0),12.62,-8,fade=.02); put(taps[3],13.72,-7)   # E: ad, reply
put(taps[4],16.22,-6); put(taps[5],16.82,-7)     # F
put(stamps[2],18.0,-3)                           # F: held
put(taps[0],20.1,-9)                             # G: pill
put(stamps[3],26.25,-5)                          # I: close
from scipy.ndimage import maximum_filter1d, uniform_filter1d
m=pyln.Meter(SR); thr=10**(-2.5/20)
def limit(x):
    g=np.minimum(1,thr/np.maximum(np.abs(x),1e-9)); w=int(.01*SR)
    g=uniform_filter1d(-maximum_filter1d(-g,w),w); return x*g
for _ in range(6):
    mix=mix*10**((-14.0-m.integrated_loudness(mix))/20); mix=limit(mix)
up=resample_poly(mix,4,1); tp=20*np.log10(np.abs(up).max())
if tp>-1.5: mix*=10**((-1.5-tp)/20)
sf.write("reel_sound.wav",mix,SR); print("LUFS",round(m.integrated_loudness(mix),2),"TP",round(20*np.log10(np.abs(resample_poly(mix,4,1)).max()),2))
