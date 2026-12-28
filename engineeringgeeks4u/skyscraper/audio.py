"""Music bed and sound effects for this episode. python3 audio.py voice.json out.wav DURATION"""
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100; A=json.load(open(sys.argv[1])); K=[l.get('joke') for l in json.load(open('lines.json'))]; T=[x for x,k in zip(A,K) if not k]; J={k:x for x,k in zip(A,K) if k}; D=float(sys.argv[3]); N=int(D*SR); mus=np.zeros(N); fx=np.zeros(N); rg=np.random.default_rng(5)
S=lambda i:T[i]['start']
W=lambda i,w:next(x[1] for x in T[i]['words'] if x[0].lower().startswith(w))
def add(b,s,t,g=1.):
    i=max(0,int(t*SR)); j=min(N,i+len(s))
    if i<N: b[i:j]+=g*s[:j-i]
tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,lo,hi=None):
    return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos') if hi else butter(2,lo,'low',fs=SR,output='sos'),x)
midi=lambda m:440*2**((m-69)/12)
# --- music: steady pulse in D minor, pads, light plucks ---
beat=60/104; ch=[(38,[62,65,69]),(34,[58,62,65]),(41,[60,65,69]),(36,[60,64,67])]
kick=lambda:(lambda t:np.sin(2*np.pi*(45*t+22*(1-np.exp(-t*28))/6))*np.exp(-t*13))(tt(.35))
def hat(): t=tt(.06); return flt(rg.standard_normal(len(t)),7000,15000)*np.exp(-t*70)
def pluck(m,d=.5): t=tt(d); f=midi(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+4*k))/k for k in(1,2,3,4))
b=0
while b*beat<D:
    t=b*beat; root,c=ch[(b//4)%4]; loud=.6 if b<8 else 1
    if b%4==0:
        x=tt(beat*4.1); env=np.minimum(1,x/.35)*np.minimum(1,(x[-1]-x)/.4); add(mus,sum(np.sin(2*np.pi*midi(m)*x+.4*np.sin(2*np.pi*.7*x+m))+.4*np.sin(2*np.pi*midi(m)*1.004*x) for m in c)*env,t,.045)
    if b%2==0: add(mus,kick(),t,.42*loud)
    for h in(0,.5):
        x=tt(beat*.48); f=midi(root); add(mus,(np.sin(2*np.pi*f*x)+.5*np.sin(4*np.pi*f*x)+.2*np.sin(6*np.pi*f*x))*np.exp(-x*4)*np.minimum(1,x*200),t+h*beat,.22)
    add(mus,hat(),t+beat/2,.12*loud)
    for h in range(4):
        if (b*4+h)%16 in(0,3,6,8,11,14): add(mus,pluck(c[(b+h)%3]+12),t+h*beat/4,.055*loud)
    b+=1
# --- effects ---
def whoosh(d=.5): x=tt(d); n=rg.standard_normal(len(x)); k=np.sin(np.pi*x/d)**2; return (flt(n,300,1400)*(1-x/d)+flt(n,1200,5000)*(x/d))*k
def thud(f=60): x=tt(.5); return np.sin(2*np.pi*f*x*(1+.5*np.exp(-x*30)))*np.exp(-x*11)+.35*flt(rg.standard_normal(len(x)),500)*np.exp(-x*22)
def clank(f=900): x=tt(.5); return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(12+6*i)) for i,r in enumerate((1,1.47,2.09,2.56,3.4)))*.4
def rumble(d): x=tt(d); return flt(rg.standard_normal(len(x)),130)*np.sin(np.pi*x/d)**.6*3.5
def windy(d): x=tt(d); n=rg.standard_normal(len(x)); return (flt(n,250,700)*(1+.5*np.sin(2*np.pi*1.1*x))+.5*flt(n,900,1700)*(1+np.sin(2*np.pi*.7*x+1)))*np.sin(np.pi*x/d)**.7
def tick(): x=tt(.05); return np.sin(2*np.pi*1700*x)*np.exp(-x*110)
def ding(f=1175): x=tt(1.4); return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(3+2*i))/(i+1) for i,r in enumerate((1,2,3.01)))
def screech(d=.45): x=tt(d); return (np.sin(2*np.pi*(2300*x-900*x*x)+3*np.sin(2*np.pi*90*x))*.5+flt(rg.standard_normal(len(x)),2500,6500)*.8)*np.exp(-x*5)
def creak(d=.7): x=tt(d); return np.sign(np.sin(2*np.pi*(38+20*x)*x))*np.exp(-((x*(38+20*x))%1)*9)*np.sin(np.pi*x/d)*.5
for i in range(0,20): add(fx,thud(90+i*3),max(0,-.55+i*.062+.28),.10)
sk=W(1,'sinks')-.25; add(fx,rumble(1.7),sk-.1,.55); add(fx,creak(1.),sk,.18); add(fx,thud(45),sk+1.25,.5)
for i in range(5): add(fx,thud(70),S(2)+.42+i*.13,.42); add(fx,clank(420),S(2)+.42+i*.13,.12)
add(fx,thud(50),S(3)+.05,.35); add(fx,ding(784),W(3,'solid'),.10)
add(fx,whoosh(.4),S(4)-.3,.35); add(fx,rumble(1.2),W(5,'get'),.45); add(fx,thud(55),W(5,'get')+1.05,.35)
for i in range(18): add(fx,clank(700+i*28),S(6)-.05+i*.075,.055)
for i in range(13): add(fx,clank(1500),W(7,'so')+.35+i*.1,.035)
add(fx,windy(2.3),S(9)-.3,.75); add(fx,creak(.9),S(9)+.35,.22)
add(fx,rumble(1.6),S(10),.4); add(fx,thud(50),S(10)+1.4,.35); add(fx,windy(2.4),S(12),.4); add(fx,creak(.8),S(13)+.5,.16); add(fx,creak(.8),S(13)+1.7,.16)
add(fx,whoosh(.45),S(14)-.15,.4); add(fx,thud(40),S(14)+.3,.6); add(fx,clank(300),S(14)+.3,.18)
for k in range(3): add(fx,whoosh(.9),S(15)+k*1.0,.18)
add(fx,ding(880),S(16),.12); add(fx,whoosh(.4),S(17)-.2,.3); add(fx,ding(1318),S(18)-.05,.14)
x=tt(max(.1,W(19,'and')-S(19))); add(fx,(np.sin(2*np.pi*(95*x+6*x*x))+.4*np.sin(2*np.pi*(190*x+12*x*x)))*np.sin(np.pi*x/x[-1])**.5,S(19),.07)
add(fx,clank(500),W(19,'and')+.05,.3); add(fx,whoosh(W(19,'brakes')-W(19,'and')),W(19,'and')+.05,.5); add(fx,screech(),W(19,'brakes'),.38); add(fx,thud(60),W(19,'brakes')+.3,.5)
for i in range(20): add(fx,clank(1700+i*30),S(20)+.1+i*.048,.03)
for i,m in enumerate((74,77,81,86,89)): add(fx,ding(midi(m)),W(20,'and')+.1+i*.11,.06)
for i,m in enumerate((62,69,74,78,81)): add(fx,ding(midi(m+12)),S(21)+.02*i,.055)
# --- jokes: the music drops away under the line, then a small drum sting ---
def snare(d=.14): x=tt(d); return flt(rg.standard_normal(len(x)),900,6000)*np.exp(-x*32)+.6*np.sin(2*np.pi*190*x)*np.exp(-x*30)
def splash(): x=tt(.8); return flt(rg.standard_normal(len(x)),5000,14000)*np.exp(-x*6)
def buzz(d=.42): x=tt(d); return (np.sign(np.sin(2*np.pi*165*x))*.3+np.sin(2*np.pi*165*x))*np.minimum(1,np.minimum(x,d-x)*60)
def bonk(): x=tt(.35); return np.sin(2*np.pi*(520*x-420*x*x))*np.exp(-x*12)
duck=np.ones(N); ax=np.arange(N)/SR
for k,v in J.items():
    a,b=v['start']-.2,v['end']+.05; duck*=1-.85*np.clip(np.minimum((ax-a)/.12,(b+.25-ax)/.25),0,1)
    e=v['end']+.02; add(fx,snare(),e,.22); add(fx,snare(),e+.12,.22); add(fx,splash(),e+.26,.16); add(fx,kick(),e+.26,.3)
mus*=duck
w=lambda k,q:next(x[1] for x in J[k]['words'] if x[0].lower().startswith(q))
add(fx,bonk(),w('bucket','bucket')-.05,.3); add(fx,clank(620),w('bucket','bucket')+.12,.12)
for z in (.12,.68,1.24): add(fx,buzz(),J['phone']['start']+z,.09)
o=mus*.62+fx; k=int(.9*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
