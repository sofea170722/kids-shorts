"""Music bed and sound effects for this episode. python3 audio.py voice.json out.wav DURATION"""
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100; A=json.load(open(sys.argv[1])); T=A; D=float(sys.argv[3]); N=int(D*SR); mus=np.zeros(N); fx=np.zeros(N); rg=np.random.default_rng(5)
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
def motor(d,f=95,wob=7): x=tt(d); return (np.sign(np.sin(2*np.pi*f*x+.5*np.sin(2*np.pi*wob*x)))*.25+np.sin(4*np.pi*f*x)*.4+flt(rg.standard_normal(len(x)),700,2600)*.5)*np.minimum(1,np.minimum(x,d-x)*6)
def fanup(d,a=90,b=420): x=tt(d); ph=2*np.pi*np.cumsum(a+(b-a)*np.clip(x/d*1.4,0,1)**1.5)/SR; return (np.sin(ph)*.5+.3*np.sin(2*ph)+flt(rg.standard_normal(len(x)),900,5000)*np.clip(x/d*1.5,0,1)*.9)*np.minimum(1,np.minimum(x*8,(d-x)*6))
def beep(f=880,d=.12): x=tt(d); return np.sin(2*np.pi*f*x)*np.minimum(1,np.minimum(x,d-x)*90)
def rattle(d,n=30): 
    o=np.zeros(int(d*SR)); 
    for _ in range(n): add(o,clank(1400+rg.random()*2200)[:int(.05*SR)],rg.random()*(d-.06),.25+rg.random()*.4)
    return o
def scrub(d): x=tt(d); return flt(rg.standard_normal(len(x)),1200,4200)*(.35+.65*np.sin(2*np.pi*3.2*x)**2)*np.minimum(1,np.minimum(x,d-x)*8)
def ping(f=2400): x=tt(.35); return np.sin(2*np.pi*f*x)*np.exp(-x*14)
def buzz(d=.42): x=tt(d); return (np.sign(np.sin(2*np.pi*165*x))*.3+np.sin(2*np.pi*165*x))*np.minimum(1,np.minimum(x,d-x)*60)
def powerdown(d=.7): x=tt(d); return np.sin(2*np.pi*(520*x-300*x*x))*np.minimum(1,(d-x)*5)*np.minimum(1,x*40)
def tada(t,ms=(64,71,76,79,83)):
    for i,m in enumerate(ms): add(fx,ding(midi(m+12)),t+.02*i,.055)
E=lambda i:T[i]['end']
# --- sounds on the picture ---
add(fx,motor(S(1)+.35),0,.07); add(fx,rattle(2.3,34),.1,.05)
d=W(1,'dies')-.1; add(fx,beep(990,.09),S(1)+.05,.1); add(fx,beep(990,.09),S(1)+.3,.1); add(fx,powerdown(),d,.16); add(fx,thud(70),d+.35,.25)
add(fx,whoosh(.4),S(2)-.2,.25); add(fx,beep(620,.1),S(2)+.1,.07); add(fx,beep(780,.14),S(2)+.22,.07)
for i in range(6): add(fx,ping(1500+(i%2)*300),S(3)+i*.55,.035)
add(fx,motor(W(4,'charges')-S(4)-.1,85),S(4),.055); c=W(4,'charges')-.12; add(fx,clank(520),c-.05,.25)
for i in range(9): add(fx,beep(440+i*75,.07),c+.1+i*.075,.05)
add(fx,whoosh(.35),W(4,'and')-.15,.25); add(fx,motor(S(5)-W(4,'and')-.1),W(4,'and')+.2,.055); add(fx,motor(1.2),S(5)-.1,.065); add(fx,rattle(1.2,18),S(5)-.1,.045); add(fx,ding(784),S(5),.06)
add(fx,motor(1.2,80,14),S(6)-.1,.06); f=W(6,'fills'); add(fx,rattle(1.0,40),f-.1,.09); add(fx,buzz(),f+.05,.09)
add(fx,whoosh(.5),S(7)-.2,.35); g=W(7,'bigger')-.15; add(fx,whoosh(.45),g,.3); add(fx,clank(380),g+.42,.35); add(fx,thud(60),g+.42,.45); add(fx,fanup(S(8)-g-.5,60,260),g+.5,.12)
add(fx,fanup(E(8)-S(8)+.3,240,430),S(8)-.1,.2); add(fx,rattle(E(8)-S(8)-.2,60),S(8)+.15,.07); add(fx,ding(880),S(9),.09); add(fx,motor(1.2),S(9),.05)
add(fx,splashy(.6),S(10)-.1,.28); add(fx,motor(1.3),S(10)-.1,.04); add(fx,buzz(),W(10,'stay'),.08)
g=W(11,'spinning')-.3; add(fx,whoosh(.4),g,.3); add(fx,clank(640),g+.4,.3); add(fx,clank(700),g+.48,.25); add(fx,motor(.8,130),g+.55,.06)
for i in range(16): add(fx,bubble(300+(i*67)%340),S(12)+i*.11,.09)
add(fx,scrub(E(12)-S(12)-.1),S(12)+.1,.16); add(fx,motor(E(12)-S(12),130),S(12),.04)
for i in range(6): add(fx,ding(2100+i*170),S(13)+i*.12,.02)
add(fx,ding(988),S(13),.08); add(fx,scrub(1.2),S(14)-.1,.13)
for i in range(9): add(fx,bubble(240+(i*53)%200),S(14)+i*.11,.1)
add(fx,splashy(.6),W(14,'soaks')+.1,.3); add(fx,buzz(),W(14,'carpet'),.07)
g=W(15,'sound')-.3; add(fx,whoosh(.4),g,.3); add(fx,clank(900),g+.4,.3)
for i in range(4): add(fx,ping(2300),S(16)+.05+i*.48,.07); add(fx,ping(2300),S(16)+.28+i*.48,.035)
for i in range(3): add(fx,ping(2300),S(17)+.05+i*.36,.06)
g=W(17,'lift')-.25; add(fx,motor(.45,170,20),g,.12); add(fx,clank(560),g+.42,.22); add(fx,ding(880),S(18),.08); add(fx,motor(1.3),S(18),.05)
h=S(19)+.3; add(fx,motor(.45),S(19)-.1,.07); add(fx,creak(.8),h,.3); add(fx,motor(.9,60,24),h,.12); add(fx,thud(70),h,.35); add(fx,buzz(),W(19,'eats')+.15,.09)
g=W(20,'camera')-.3; add(fx,whoosh(.4),g,.3); add(fx,clank(1000),g+.4,.3); add(fx,whoosh(.4),W(20,'and')-.2,.25); g=W(20,'ai'); add(fx,clank(1200),g+.05,.2)
for i in range(5): add(fx,beep(700+i*160,.05),g+.15+i*.07,.05)
add(fx,beep(1320,.08),W(21,'spots')-.05,.09); add(fx,beep(1320,.08),W(21,'sock')-.05,.09); add(fx,motor(1.4),W(21,'and')-.1,.06); add(fx,whoosh(.7),W(21,'drives'),.12)
add(fx,ding(988),S(22),.08); add(fx,motor(1.4),S(22),.05); add(fx,rattle(1.2,14),S(22),.035); add(fx,splashy(.4),W(23,'filthy')-.15,.22); add(fx,buzz(),W(23,'filthy')-.05,.08)
k=W(24,'and')-.1; add(fx,clank(420),S(24)-.05,.22); add(fx,scrub(k-S(24)-.1),S(24)+.2,.15)
for i in range(13): add(fx,bubble(300+(i*61)%300),S(24)+.3+i*.12,.1)
add(fx,fanup(E(24)-k+.3,120,240),k,.13); tada(S(25)); add(fx,motor(2.6),S(26),.045)
for i in range(16): add(fx,ding(midi(76+[0,3,7,10,12][i%5])),S(26)+.3+i*.05,.018)
tada(E(26)+.15,(67,74,79,83)); add(fx,whoosh(.35),E(26)+.02,.3)
o=mus*.62+fx; k=int(.8*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
