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
# --- music: steady pulse in E minor, pads, light plucks ---
beat=60/112; ch=[(40,[59,64,67]),(36,[60,64,67]),(43,[59,62,67]),(38,[57,62,66])]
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
def bubble(f=300): x=tt(.12); return np.sin(2*np.pi*(f*x+1400*x*x))*np.exp(-x*22)
def splashy(d=.9): x=tt(d); return flt(rg.standard_normal(len(x)),500,5000)*np.minimum(1,x*30)*np.exp(-x*5)
def horn(d=.9): x=tt(d); return sum(np.sin(2*np.pi*f*x+.3*np.sin(2*np.pi*f*x)) for f in (138.6,174.6))*np.minimum(1,np.minimum(x,d-x)*14)*.5
def slidew(d=1.1): x=tt(d); return np.sin(2*np.pi*(950*x-330*x*x))*np.minimum(1,np.minimum(x,d-x)*20)
w=lambda k,q:next(x[1] for x in J[k]['words'] if x[0].lower().startswith(q))
for i in range(14): add(fx,thud(85),i*.055,.08)
s=W(1,'sags')-.2; add(fx,creak(1.),s,.24); add(fx,rumble(1.2),s,.35); add(fx,splashy(),s+.7,.4)
add(fx,slidew(),J['slide']['start']-.05,.07); add(fx,splashy(),J['slide']['start']+1.02,.4)
for i in range(6): add(fx,bubble(260+i*60),J['slide']['start']+1.2+i*.1,.1)
add(fx,whoosh(.5),S(2)-.15,.4); add(fx,clank(420),S(2)+.35,.25)
for i in range(14): add(fx,clank(900+i*50),S(2)+.35+i*.05,.04)
add(fx,creak(.8),S(2)+.5,.16); add(fx,horn(.8),S(5)+.1,.13); add(fx,thud(48),W(5,'ships')+.25,.6); add(fx,clank(260),W(5,'ships')+.25,.22)
add(fx,rumble(1.5),S(6)-.15,.6); add(fx,splashy(1.1),S(6)+.3,.4); add(fx,splashy(1.1),S(6)+.5,.4); add(fx,thud(42),S(6)+1.15,.5); add(fx,ding(784),S(7),.08)
for i in range(3): add(fx,thud(48),W(7,'push')+i*.45,.28)
add(fx,horn(.9),S(8)+.1,.12)
s=W(9,'towers')-.1; add(fx,creak(1.),s,.3); add(fx,rumble(1.2),s,.4); add(fx,creak(.7),w('hug',"falling")-.1,.34); add(fx,slidew(.6),w('hug',"falling"),.05)
add(fx,thud(38),S(10)+.42,.85); add(fx,thud(38),S(10)+.58,.85); add(fx,clank(240),S(10)+.42,.2)
s=W(11,'pull')-.1; add(fx,creak(.5),s,.2); add(fx,clank(520),s+.45,.3); add(fx,ding(880),S(12),.09)
add(fx,windy(5.2),S(13)-.2,.6)
for i in range(4): add(fx,creak(.6),S(13)+.3+i*1.1,.13)
for i in range(6): add(fx,bubble(420+i*30),J['coffee']['start']+.5+i*.28,.12)
for i in range(18): add(fx,clank(700+i*30),S(14)+i*.045,.05)
add(fx,windy(2.2),W(15,'wind')-.2,.45); add(fx,ding(988),S(16),.09)
x=tt(1.6); add(fx,flt(rg.standard_normal(len(x)),5000,9000)*np.minimum(1,x)*.5,S(17)+.4,.12); add(fx,creak(.9),W(17,'road')-.2,.34); add(fx,thud(52),W(17,'road'),.45)
add(fx,whoosh(.45),S(18)-.1,.35); add(fx,clank(620),S(18)+.42,.35); add(fx,whoosh(.8),S(19),.2); add(fx,clank(800),S(19)+.8,.2); add(fx,whoosh(.7),W(19,'cold')-.1,.2)
for i in range(6): add(fx,ding(2100+i*170),W(19,'cold')+i*.16,.018)
add(fx,whoosh(.8),S(20),.3)
for i in range(16): add(fx,ding(midi(76+[0,3,7,10,12][i%5])),W(20,'and')+.05+i*.04,.022)
for i,m in enumerate((64,71,76,79,83)): add(fx,ding(midi(m+12)),S(21)+.02*i,.055)
add(fx,splashy(.6),J['end']['start']-.1,.14); add(fx,bubble(330),J['end']['end']+.75,.14)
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
o=mus*.62+fx; k=int(.9*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
