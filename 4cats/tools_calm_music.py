import numpy as np, wave, sys
sr=44100; dur=9.0; n=int(sr*dur); L=np.zeros(n); R=np.zeros(n)
def m2f(m): return 440*2**((m-69)/12)
def piano(f,t0,d,amp,pan):
    i=int(t0*sr); N=int(d*sr); t=np.arange(N)/sr
    env=np.exp(-t*2.2)*(1-np.exp(-t*300))
    s=sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-t*h*0.6) for h,a in [(1,1),(2,.35),(3,.12),(4,.05)])
    s*=env*amp; e=min(n,i+N); L[i:e]+=s[:e-i]*(1-pan); R[i:e]+=s[:e-i]*pan
def pad(ms,t0,d,amp):
    i=int(t0*sr); N=int(d*sr); t=np.arange(N)/sr
    env=np.minimum(1,t/0.6)*np.minimum(1,(d-t)/0.6)
    for m in ms:
        f=m2f(m)
        L[i:i+N][:n-i]+= (amp*env*np.sin(2*np.pi*f*0.998*t))[:n-i]
        R[i:i+N][:n-i]+= (amp*env*np.sin(2*np.pi*f*1.002*t))[:n-i]
beat=60/72
chords=[[53,57,60,64],[57,60,64,67],[50,53,57,60],[46,50,53,57],[48,52,55,60]]  # Fmaj7 Am7 Dm7 Bbmaj7 C
arp=[0,2,1,3,2,1,3,2]
for k,c in enumerate(chords):
    t0=k*2*beat
    pad([c[0]-12]+c[:3],t0,2*beat+0.5,0.025)
    for j in range(4):
        m=c[arp[j]]+12
        piano(m2f(m),t0+j*beat/2,2.5,0.12,0.35+0.3*(j%2))
    piano(m2f(c[0]-12),t0,3.0,0.10,0.5)
piano(m2f(77),5*2*beat-0.05,3.0,0.10,0.5)  # last high note
# simple reverb
for d,g in [(0.031,.35),(0.047,.3),(0.071,.25),(0.113,.2),(0.167,.15)]:
    k=int(d*sr); L[k:]+=g*L[:-k]*0.6; R[k:]+=g*R[:-k]*0.6
x=np.stack([L,R],1); x/=np.abs(x).max()/0.6
fade=np.ones(n); fo=int(1.2*sr); fade[-fo:]=np.linspace(1,0,fo); fade[:int(0.3*sr)]=np.linspace(0,1,int(0.3*sr)); x*=fade[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
