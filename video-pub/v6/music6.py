import numpy as np, wave
sr=44100; bpm=120; beat=60/bpm; dur=38.0; n=int(sr*dur)
L=np.zeros(n); R=np.zeros(n)
rng=np.random.default_rng(5)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*sr)
    if i>=n or i<0: return
    j=min(n,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*(1-pan)*.7; R[i:j]+=s*(1+pan)*.7
def env(len_s,a=.005,d=.3):
    t=np.arange(int(len_s*sr))/sr; return np.minimum(t/a,1)*np.exp(-t/d)
def lp(x,k=4): return np.convolve(x,np.ones(k)/k,'same')
def kick(g=1):
    t=np.arange(int(.4*sr))/sr; f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/sr
    return np.tanh(2*np.sin(ph)*np.exp(-t*8))*g
def snare():
    s=rng.standard_normal(int(.25*sr)); t=np.arange(len(s))/sr
    return lp(s,2)*np.exp(-t*18)*.8+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.6
def hat(o=False):
    s=np.diff(rng.standard_normal(int((.18 if o else .05)*sr)+1)); return s*env(len(s)/sr,.001,.06 if o else .012)
def pluck(f,len_s=.45):
    t=np.arange(int(len_s*sr))/sr
    return (np.sign(np.sin(2*np.pi*f*t))*.3+np.sin(2*np.pi*f*t))*env(len_s,.002,.12)
def pad(fs,len_s,bright=1.0):
    t=np.arange(int(len_s*sr))/sr
    s=sum(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.005*t)+.25*bright*np.sin(4*np.pi*f*t) for f in fs)
    e=np.minimum(t/.3,1)*np.minimum((len_s-t)/.3,1); return s*e/len(fs)
def bass(f,len_s):
    t=np.arange(int(len_s*sr))/sr; return np.tanh(1.5*np.sin(2*np.pi*f*t))*env(len_s,.004,len_s*.6)
def riser(len_s):
    s=rng.standard_normal(int(len_s*sr)); k=np.linspace(0,1,len(s)); return lp(s,3)*k**2.5
def impact():
    t=np.arange(int(2.0*sr))/sr; b=np.sin(2*np.pi*(38+40*np.exp(-t*6))*t)*np.exp(-t*2.2)
    nz=lp(rng.standard_normal(len(t)),5)*np.exp(-t*3.5)*.5; return b+nz
def whoosh(len_s=.45):
    w=rng.standard_normal(int(len_s*sr)); k=np.arange(len(w))/len(w); return lp(w,3)*np.sin(np.pi*k)**3
def pop():
    t=np.arange(int(.12*sr))/sr; return np.sin(2*np.pi*(900-500*t/.12)*t)*np.exp(-t*40)
def tick():
    t=np.arange(int(.03*sr))/sr; return np.sin(2*np.pi*2400*t)*np.exp(-t*160)
def ding():
    t=np.arange(int(.9*sr))/sr; return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t))*np.exp(-t*5)
nf=lambda m:440*2**((m-69)/12)
chords=[[57,60,64,67],[53,57,60,64],[48,52,55,59],[55,59,62,65]]  # Am7 Fmaj7 Cmaj7 G7
# intro 0-3.5 : pad filtré, kick doux, riser
add(pad([nf(m) for m in chords[0]],3.6,.2),0,0,.16)
for q in range(7): add(kick(),q*beat,0,.35); add(hat(),q*beat+beat/2,.3,.12)
for q in range(4): add(pluck(nf(chords[0][q%4]+12)),2.0+q*beat/2,(-.3 if q%2 else .3),.10)
add(riser(1.5),2.0,0,.18)
def groove(t0,t1,full=True):
    b=0;t=t0
    while t<t1-1e-6:
        ch=chords[b%4]; blen=min(4*beat,t1-t)
        add(pad([nf(m) for m in ch],blen,1.0),t,0,.10)
        for q in range(4):
            tt=t+q*beat
            if tt>=t1: break
            add(kick(),tt,0,.8)
            if q in(1,3): add(snare(),tt,.05,.32)
            for e in range(2):
                add(hat(e==1 and q==3),tt+e*beat/2,.35 if e else -.35,.11 if e else .07)
            add(bass(nf(ch[0]-24),beat/2*.9),tt+beat/2,0,.42)
        if full:
            arp=[0,2,1,3,2,1,3,2]
            for k,a in enumerate(arp):
                tt=t+k*beat/2
                if tt<t1: add(pluck(nf(ch[a]+12)),tt,(-.4 if k%2 else .4),.08)
        t+=4*beat;b+=1
groove(3.5,27.5)
groove(31.5,37.0,full=True)
# impacts
for tt in (3.5,31.5): add(impact(),tt,0,.9)
add(riser(1.0),30.5,0,.2)
# break + 3 coups
add(riser(.5)[::-1]*0+riser(.5),27.5,0,.15)
for tt in (28.5,29.5,30.5):
    add(kick(),tt,0,1.0); add(impact()[:int(.7*sr)],tt,0,.45)
    add(pad([nf(m) for m in [45,52,57,60]],.6,1.5)*env(.6,.003,.25),tt,0,.35)
# accord final
add(pad([nf(m) for m in [45,57,60,64,67]],1.2,1.0),37.0-0.01,0,.25); add(kick(),37.0,0,.9)
# souffles aux coupes
for tt in (2.0,6.0,10.5,15.0,19.5,24.5): add(whoosh(),tt-.3,0,.22)
for tt in (3.5,31.5): add(whoosh(.6),tt-.35,0,.18)
# sons d'interface
for tt in (7.4,8.1,8.8,11.9,12.5,13.1,16.0,16.5,16.9,17.3,23.2,25.4,26.6,27.2,27.75,32.6): add(pop(),tt,0,.22)
k=16.1
while k<17.6: add(tick(),k,.2,.08); k+=0.045+0.06*((k-16.1)/1.5)**2
add(tick()*3,34.9,0,.5); add(pop(),34.9,0,.3); add(ding(),35.4,0,.22)
t=np.arange(n)/sr; fade=np.minimum(t/.3,1)*np.minimum((dur-t)/1.0,1)
L*=fade; R*=fade
m=max(np.abs(L).max(),np.abs(R).max()); L/=m*1.1; R/=m*1.1
x=(np.stack([L,R],1)*32767).astype('<i2')
w=wave.open('/home/user/work/v6/music6.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()
print('ok')
