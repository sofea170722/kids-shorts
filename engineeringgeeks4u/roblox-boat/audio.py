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
def motor(d,f=95,wob=7): x=tt(d); return (np.sign(np.sin(2*np.pi*f*x+.5*np.sin(2*np.pi*wob*x)))*.25+np.sin(4*np.pi*f*x)*.4+flt(rg.standard_normal(len(x)),700,2600)*.5)*np.minimum(1,np.minimum(x,d-x)*6)
def fanup(d,a=90,b=420): x=tt(d); ph=2*np.pi*np.cumsum(a+(b-a)*np.clip(x/d*1.4,0,1)**1.5)/SR; return (np.sin(ph)*.5+.3*np.sin(2*ph)+flt(rg.standard_normal(len(x)),900,5000)*np.clip(x/d*1.5,0,1)*.9)*np.minimum(1,np.minimum(x*8,(d-x)*6))
def ping(f=2400): x=tt(.35); return np.sin(2*np.pi*f*x)*np.exp(-x*14)
def buzz(d=.42): x=tt(d); return (np.sign(np.sin(2*np.pi*165*x))*.3+np.sin(2*np.pi*165*x))*np.minimum(1,np.minimum(x,d-x)*60)
def tada(t,ms=(64,71,76,79,83)):
    for i,m in enumerate(ms): add(fx,ding(midi(m+12)),t+.02*i,.055)
E=lambda i:T[i]['end']
# --- sounds on the picture ---
def quack(f=430): x=tt(.2); return np.sign(np.sin(2*np.pi*(f*x-500*x*x)))*np.exp(-x*9)*.4+flt(rg.standard_normal(len(x)),900,2600)*np.exp(-x*14)*.4
def pops(t,n=8,g=.1,d=.12):
    for i in range(n): add(fx,bubble(240+(i*73)%320),t+i*d,g)
add(fx,slidew(.4),0,.05); add(fx,splashy(1.1),.4,.5); add(fx,thud(48),.42,.7); add(fx,windy(2.),.6,.08)
s=W(1,'sinks')-.45; add(fx,buzz(),s+.4,.06); add(fx,slidew(1.2),s,.06); pops(s+.3,16,.12,.13); add(fx,thud(40),s+1.4,.6)
p=w('sub','submarine')-.15
for i in range(2): add(fx,ding(1480),p+.75+i*.5,.045)
add(fx,quack(),p+1.0,.12)
for i in range(10): add(fx,thud(120+i*9),S(2)+.25+i*.09,.2); add(fx,whoosh(.25),S(2)+.25+i*.09,.12)
add(fx,clank(620),W(2,'thin')-.3,.35); add(fx,splashy(.8),S(3)+.2,.35); add(fx,whoosh(.5),W(3,'pushes'),.3)
for i in range(3): add(fx,thud(56),W(3,'and')+i*.4,.25)
add(fx,ding(784),S(4),.09)
for i in range(3): add(fx,creak(.5),S(5)+.1+i*.55,.14)
s=W(5,'so')-.1; add(fx,slidew(.7),s,.07); add(fx,splashy(1.),s+.45,.5); add(fx,thud(52),s+.5,.5); pops(s+.9,8,.1); add(fx,quack(),J['up']['end']-.1,.1)
for i in range(9): add(fx,clank(420+i*45),S(6)+.05+i*.07,.1)
for i in range(6): add(fx,thud(62),W(6,'and')+.35+i*.09,.3); add(fx,clank(300+i*20),W(6,'and')+.35+i*.09,.06)
add(fx,creak(.8),S(7)+.05,.22); add(fx,whoosh(.6),W(7,'water'),.3); add(fx,splashy(.6),W(7,'and')+.2,.2); add(fx,ding(880),S(8),.09)
s=W(9,'rips')-.05; add(fx,motor(.8,80),S(9)-.05,.04); add(fx,creak(.7),s-.1,.4); add(fx,clank(230),s,.5); add(fx,thud(42),s,.8); add(fx,splashy(1.),s+.1,.35)
a_=J['drill']['start']-.05; b_=w('drill','to')-.1; add(fx,motor(b_-a_,150,30),a_,.15); pops(a_,18,.06,.17); add(fx,clank(700),b_,.3); add(fx,splashy(1.4),b_,.5); pops(b_+.2,9,.12)
for i in range(3): add(fx,thud(58),S(10)+.68+i*.22,.45); add(fx,clank(520+i*70),S(10)+.68+i*.22,.2)
add(fx,splashy(1.1),S(11),.3); pops(S(11)+.1,9,.11)
for i in range(3): add(fx,ding(880+i*110),W(11,'others')-.15+i*.1,.05)
add(fx,ding(988),S(12),.09); add(fx,windy(1.6),S(13),.12); add(fx,buzz(),W(13,'drifts'),.07); add(fx,splashy(.5),S(13)+.5,.12)
q=J['duck']['start']; add(fx,motor(1.9,130,16),q-.6,.05); add(fx,quack(),q+.55,.2); add(fx,quack(470),q+.78,.2)
add(fx,whoosh(.4),S(14),.3); add(fx,thud(55),S(14)+.48,.6); add(fx,clank(380),S(14)+.48,.25); add(fx,whoosh(.3),W(14,'propeller')-.2,.25); add(fx,clank(820),W(14,'propeller')+.25,.3); add(fx,clank(640),W(14,'rudder')+.1,.3)
add(fx,fanup(E(15)-S(15)+.3,60,120),S(15)-.1,.14); pops(S(15),24,.07,.15); add(fx,whoosh(.7),W(15,'so'),.35); add(fx,creak(.5),W(15,'rudder'),.12); add(fx,splashy(.9),W(15,'rudder')+.3,.18)
s=W(16,'treasure')-.25; add(fx,creak(.4),s-.1,.18); tada(s+.1)
for i in range(22): add(fx,ding(1500+(i*317)%1500),S(17)+.2+i*.055,.03); add(fx,clank(1700+(i*211)%900),S(17)+.45+i*.05,.05)
s=S(18); add(fx,creak(.9),s-.1,.3); add(fx,slidew(1.1),s,.07); add(fx,splashy(1.),s+.2,.45); pops(s+.4,14,.12); add(fx,thud(40),s+1.3,.6)
p=w('end','very')-.1; add(fx,ding(1480),p+.8,.045); add(fx,ding(1480),p+1.3,.045); add(fx,quack(),J['end']['end']+.65,.18); pops(J['end']['end']+.3,8,.07)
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
