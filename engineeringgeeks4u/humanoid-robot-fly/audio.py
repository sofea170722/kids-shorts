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
add(fx,windy(S(1)),0,.14); add(fx,beep(900,.07),.12,.08); add(fx,beep(1200,.1),.22,.08); add(fx,servo(.5,260,480),W(0,'flies')-.4,.06)
add(fx,whoosh(.4),S(1)+.05,.3); add(fx,clank(420),S(1)+.45,.4); add(fx,thud(60),S(1)+.45,.4); s=W(1,'and')-.1; add(fx,jet(S(2)-s-.12,.24),s,1.); add(fx,firework(min(2.2,S(2)-s-.2)),s+.1,.1); add(fx,rumble(1.),s,.4)
for n in range(2): add(fx,whoosh(.3),S(2)+.2+n*.18,.3); add(fx,clank(420+n*80),S(2)+.62+n*.18,.35)
g=W(3,'arms')-.5
for n in range(2): add(fx,whoosh(.3),g+.25+n*.18,.3); add(fx,clank(620+n*90),g+.68+n*.18,.32)
b=W(3,'blasting')-.12; add(fx,fanup(.6,120,700),b-.3,.1); add(fx,jet(S(5)-b+.4,.13,.4),b,1.); add(fx,rumble(1.8),b,.45); add(fx,thud(54),W(3,'down'),.35); add(fx,thud(48),W(3,'robot'),.35); add(fx,ding(784),S(4),.07)
add(fx,windy(1.9),S(5)-.05,.55); f=W(5,'flips')-.3; add(fx,slidew(1.),f,.07); add(fx,jet(S(6)-f-.05,.15,.05),f,1.); add(fx,whoosh(.5),f,.45)
add(fx,jet(S(7)-S(6),.11),S(6)-.12,1.)
for n in range(3): add(fx,servo(.35,280+60*(n%2),460-60*(n%2)),S(6)+.05+n*.42,.09)
add(fx,windy(S(8)-S(7)),S(7)-.1,.45); add(fx,jet(S(8)-S(7)+.1,.09),S(7)-.1,1.)
for n in range(5): add(fx,servo(.3,280+80*(n%2),480-80*(n%2)),S(7)+.25+n*.75,.08)
add(fx,ding(988),S(8),.09); add(fx,jet(S(10)-S(8),.075),S(8)-.1,1.); x=tt(1.5); add(fx,flt(rg.standard_normal(len(x)),4000,9000)*np.minimum(1,x*2)*(.6+.4*np.sin(2*np.pi*11*x)),S(9)+.25,.14)
for n in range(3): add(fx,beep(990,.1),W(9,'cooks')-.1+n*.22,.09)
add(fx,jet(S(12)-S(10),.05),S(10)-.1,1.)
for n in range(4): add(fx,clank(520+n*110),S(10)+.45+n*.13,.3)
add(fx,whoosh(.5),W(11,'air')-.1,.2); add(fx,ding(880),W(11,'away'),.07); add(fx,ding(784),S(12),.08); d=W(13,'minutes')-.1; add(fx,jet(d+.2-S(12),.075),S(12)-.1,1.)
for n in range(4): add(fx,beep(880,.07),S(13)+.2+n*.28,.07)
for n in range(3): add(fx,thud(90),d-.45+n*.2,.3)
add(fx,powerdown(.6),d+.1,.16); add(fx,slidew(.7),d+.3,.08)
add(fx,jet(S(15)-S(14),.08),S(14)-.12,1.); add(fx,servo(.6,240,560),S(14)+.15,.1); add(fx,clank(520),S(14)+.72,.35); add(fx,clank(640),S(14)+.92,.35)
add(fx,windy(S(17)-S(15)+.1),S(15)-.1,.5); add(fx,jet(S(17)-S(15),.09),S(15)-.1,1.); add(fx,whoosh(.8),S(15)-.1,.45); add(fx,ding(880),W(15,'wings'),.06); add(fx,whoosh(.7),W(15,'jets')-.3,.35); add(fx,whoosh(.9),S(16)-.1,.45); add(fx,ding(988),S(16),.07)
h=W(17,'like')-.12; add(fx,slidew(h-S(17)+.08),S(17)-.08,.11); add(fx,whoosh(h-S(17)+.08),S(17)-.08,.5); add(fx,boom(),h,.95); add(fx,rattle(.9,30),h+.15,.14); add(fx,servo(.25,300,420),h+.6,.06); add(fx,servo(.25,420,300),h+.85,.06)
add(fx,windy(1.4),S(18)-.1,.35); add(fx,jet(S(19)-S(18),.07),S(18)-.12,1.); fi=W(19,'fires')-.1; kn=W(19,'bends')-.1; add(fx,jet(fi-S(19)+.2,.08),S(19)-.1,1.); add(fx,jet(kn-fi+.3,.17,.1),fi,1.); add(fx,rumble(1.5),fi+.2,.45); add(fx,servo(.4,460,220),kn-.1,.1); add(fx,thud(52),kn+.14,.7); add(fx,clank(300),kn+.14,.2); add(fx,ding(988),kn+.4,.08); add(fx,servo(.5,560,240),kn+.5,.07); add(fx,clank(560),kn+1.,.2)
tada(S(20)); e=S(21)-.1; add(fx,fanup(.4,120,700),e-.1,.08); add(fx,jet(S(22)-e-.1,.16,.15),e+.05,1.); add(fx,rumble(1.2),e+.1,.4); add(fx,whoosh(.8),e+.4,.4)
c=S(22)-.12; add(fx,meow(.5,640),c+.15,.16); add(fx,fanup(.5,300,1200),c+.5,.07); add(fx,jet(D-c-1.2,.06,.1),c+.95,1.); add(fx,meow(.7,760),c+1.25,.15); tada(c+1.05); add(fx,meow(.45,700),E(22)+.8,.12)
o=mus*.62+fx; k=int(.8*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
