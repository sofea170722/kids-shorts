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
def servo(d=.4,a=220,b=520): x=tt(d); f=a+(b-a)*x/d; ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)*.5+.35*np.sign(np.sin(ph))*.4+.2*np.sin(3*ph))*np.minimum(1,np.minimum(x,d-x)*25)
def spring(d=.6): x=tt(d); return np.sin(2*np.pi*(260*x+30*np.sin(2*np.pi*13*x)/13))*np.exp(-x*6)
def meow(d=.55,f=620): x=tt(d); ph=2*np.pi*np.cumsum(f*(1+.45*np.sin(np.pi*x/d)))/SR; return (np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*x/d)**.8*.5
def glassy(d=.9):
    o=np.zeros(int(d*SR))
    for _ in range(38): add(o,ding(2200+rg.random()*4200)[:int(.22*SR)],rg.random()**2*(d-.25),.12+rg.random()*.2)
    add(o,flt(rg.standard_normal(int(.18*SR)),3000,12000)*np.exp(-tt(.18)*24),0,1.1); return o
def clink(f=2600): x=tt(.5); return (np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.32*x))*np.exp(-x*13)
def glide(d=.5): x=tt(d); return flt(rg.standard_normal(len(x)),500,1800)*np.minimum(1,np.minimum(x,d-x)*12)
def jet(d,lvl=1.,up=.12): x=tt(d); n=rg.standard_normal(len(x)); return (flt(n,90,500)*1.5+flt(n,500,2600)*.8+flt(n,3000,8000)*.25+.22*np.sin(2*np.pi*(1450*x+6*np.sin(2*np.pi*5*x))))*np.minimum(1,np.minimum(x/up,(d-x)/.18))*lvl
def boom(): x=tt(2.); return np.sin(2*np.pi*(46*x+3*(1-np.exp(-x*9))))*np.exp(-x*3)+flt(rg.standard_normal(len(x)),700)*np.exp(-x*4)*1.4
def firework(d=2.2): x=tt(d); return np.sin(2*np.pi*(700*x+420*x*x+22*np.sin(2*np.pi*7*x)))*np.minimum(1,np.minimum(x*8,(d-x)*5))*.6
def squeak(d=.32,f=900): x=tt(d); ph=2*np.pi*np.cumsum(f+500*np.sin(np.pi*x/d)+60*np.sin(2*np.pi*38*x))/SR; return (np.sin(ph)+.4*np.sin(2*ph))*np.minimum(1,np.minimum(x,d-x)*40)*.5
def drone(d,f=46): x=tt(d); return (np.sin(2*np.pi*f*x)+.7*np.sin(2*np.pi*f*1.06*x)+.4*np.sin(2*np.pi*f*2.02*x))*np.minimum(1,np.minimum(x*2,(d-x)*3))
def hiss(d=.6): x=tt(d); return flt(rg.standard_normal(len(x)),3000,11000)*np.minimum(1,np.minimum(x*20,(d-x)*6))
def flowy(d):
    o=np.zeros(int(d*SR)); t=0
    while t<d-.15: add(o,bubble(150+rg.random()*260),t,.5+rg.random()*.5); t+=.05+rg.random()*.07
    return o
def scamper(d=.8):
    o=np.zeros(int(d*SR))
    for n in range(int(d/.055)): add(o,thud(190)[:int(.05*SR)],n*.055,.6)
    return o
add(fx,drone(S(1)+.2),0,.32); add(fx,buzz(.12),.35,.1); add(fx,buzz(.08),.52,.08); add(fx,thud(44),.1,.6); add(fx,servo(.7,120,220),.5,.09)
add(fx,clank(300),S(1),.25); r_=W(1,'and')-.1
for n in range(int((S(2)-r_-.1)/.238)): add(fx,squeak(.2,700+150*(n%3)),r_+n*.238,.085); add(fx,clank(380+40*(n%2)),r_+n*.238+.05,.12)
for n in range(6): add(fx,whoosh(.2),S(2)+.05+n*.15,.15); add(fx,clank(700+n*60),S(2)+.2+n*.15,.14)
add(fx,hiss(1.1),S(3),.2); add(fx,hiss(.7),W(3,'short')-.15,.22); p=W(3,'pull')-.5
for n in range(2): add(fx,hiss(.5),p+.05+n*1.366,.16); add(fx,servo(.6,200,420),p+.05+n*1.366,.05)
add(fx,ding(784),S(4),.08); add(fx,whoosh(.9),S(4)+.1,.22); add(fx,meow(.35,900),S(5)+.1,.18); add(fx,hiss(.35),S(5)+.3,.2); add(fx,scamper(.9),S(5)+.5,.35); add(fx,slidew(.4),S(5)+.5,.05); add(fx,ding(330),S(5)+1.3,.07)
add(fx,whoosh(.7),S(6)+.1,.3); add(fx,thud(110),S(6)+.95,.2)
for n in range(12): add(fx,beep(700+n*70,.04),S(7)+.1+n*.07,.03)
q=W(7,'feels')-.25; add(fx,ding(1175),q,.12); add(fx,ding(1480),q+.35,.05); add(fx,ding(988),q+.7,.05); tada(S(8)); add(fx,meow(.6,430),W(8,'blends'),.12)
k=S(9)+.25; add(fx,clank(900),k,.3); add(fx,powerdown(.6),k,.12); add(fx,drone(1.9,40),k,.2); h=W(9,'dark')-.15; add(fx,thud(56),h,.9); add(fx,clank(260),h,.35); add(fx,rattle(.5,14),h+.05,.12)
add(fx,servo(.3,300,700),W(10,'heat')-.2,.1); add(fx,clank(1100),W(10,'heat')+.02,.25); add(fx,fanup(.5,300,900),W(10,'heat'),.05); add(fx,drone(2.8,62),S(11)-.1,.14)
for n in range(4): add(fx,ping(1500),S(11)+.1+n*.6,.08)
add(fx,meow(.3,700),S(11)+.85,.07); add(fx,servo(.35,260,520),S(12)+.05,.08); add(fx,meow(.5,820),S(12)+.25,.18); add(fx,ding(880),S(12)+.25,.06)
for n in range(9): add(fx,clank(270+30*(n%3)),S(13)+n*.17,.3)
add(fx,buzz(.35),W(13,'locked'),.09); add(fx,ding(784),W(14,'melts'),.07); m=S(15)-.1; add(fx,drone(2.,110),m,.12); f=W(15,'it')-.1; o_=W(15,'then')-.1
for n in range(6): add(fx,glide(.22),m+.1+n*.25,.12)
add(fx,flowy(f-m-.6),m+.75,.2); add(fx,flowy(o_-f+.2),f,.28); add(fx,thud(90),o_-.05,.25); add(fx,hiss(.8),o_+.55,.16); add(fx,clank(1200),o_+1.25,.3); add(fx,ding(1175),o_+1.4,.09)
for n in range(3): add(fx,thud(150),S(16)+.1+n*.52,.16)
add(fx,ding(988),S(16),.08); add(fx,drone(1.7,42),S(17)-.05,.5); add(fx,boom(),S(17)-.05,.35); add(fx,servo(1.,90,180),S(17),.1)
add(fx,whoosh(.35),S(18),.35); add(fx,thud(48),S(18)+.4,.9); add(fx,clank(420),S(18)+.4,.3); z=W(19,'press')+.1; add(fx,whoosh(.3),S(19)-.05,.25); add(fx,clank(800),z,.45); add(fx,buzz(.25),z,.16); add(fx,powerdown(.9),z+.05,.22); add(fx,servo(.75,320,70),z+.05,.1); add(fx,thud(70),z+.75,.35)
tada(S(20)); add(fx,ding(1480),S(21)+.3,.1); add(fx,ding(1760),S(21)+.48,.07); add(fx,clink(2200),W(21,'good'),.07); c=S(22)-.12+1.05; add(fx,meow(.45,640),S(22)-.05,.12); add(fx,clank(800),c,.45); add(fx,buzz(.2),c,.14); add(fx,powerdown(.6),c+.05,.18); add(fx,clink(1900),c+.3,.1); tada(c+.35,(67,74,79,83)); add(fx,meow(.6,520),c+.75,.16)
o=mus*.62+fx; k=int(.8*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
