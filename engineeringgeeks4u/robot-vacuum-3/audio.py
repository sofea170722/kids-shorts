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
add(fx,motor(S(1)+.3),0,.07); add(fx,rattle(2.6,50),.1,.05); s=S(1)-.1+.45
for k in range(4): add(fx,thud(75),s+k*.507,.6*.75**k); add(fx,clank(320),s+k*.507,.14*.75**k)
add(fx,whoosh(.5),S(2)-.05,.4); add(fx,clank(300),S(2)+.5,.4); add(fx,thud(50),S(2)+.5,.6); add(fx,motor(.9,48,9),S(2)+.75,.1)
add(fx,motor(E(3)-S(3)+.3,52,8),S(3)-.1,.13)
for k in range(4): add(fx,thud(58),S(3)+.45+k*.42,.35)
add(fx,ding(784),S(4),.09); add(fx,motor(1.1,55,8),S(4)-.1,.08); add(fx,motor(.6,60,10),S(5)-.08,.12); h=S(5)-.08+.62
for k in range(3): add(fx,thud(55),h+k*.683,.7*.7**k); add(fx,creak(.35),h+k*.683,.2*.7**k)
add(fx,buzz(),h+.15,.07); add(fx,whoosh(.45),S(6)-.05,.35); add(fx,clank(640),S(6)+.42,.35); add(fx,clank(760),S(6)+.5,.25); add(fx,servo(.4),S(6)+.55,.07)
add(fx,servo(.5,520,200),S(7)-.05,.1); add(fx,clank(480),S(7)+.45,.2); add(fx,motor(1.2,110),S(7)+.45,.05); add(fx,rattle(1.,24),S(7)+.7,.04); add(fx,servo(.6,200,620),W(7,'and')+.15,.11); add(fx,ding(880),W(7,'tall'),.07)
add(fx,ding(784),S(8),.08); add(fx,creak(.8),S(9)+.1,.12); f=W(9,'it')-.1; add(fx,slidew(.55),f,.07); add(fx,thud(52),f+.55,.8); add(fx,clank(250),f+.55,.4); add(fx,thud(70),f+.9,.3); add(fx,rattle(.5,12),f+.6,.1)
add(fx,whoosh(.4),S(10)-.05,.3); add(fx,clank(900),W(10,'balance')+.02,.3)
for i_ in range(5): add(fx,beep(700+i_*150,.05),W(10,'sensor')+i_*.06,.045)
p=S(11)+.65; add(fx,whoosh(.6),p-.6,.3); add(fx,thud(95),p,.55)
for k in range(4): add(fx,servo(.32,300+60*(k%2),480-60*(k%2)),p+.15+k*.62,.075*.85**k)
add(fx,ding(988),W(11,'catch')+.35,.08); add(fx,ding(784),S(12),.07); h=S(13)-.05
for k in range(3): add(fx,thud(88),h+.357+k*.714,.5); add(fx,clank(420),h+.357+k*.714,.13)
add(fx,whoosh(.4),W(14,'3d')-.35,.3); add(fx,clank(1000),W(14,'3d')+.05,.32); add(fx,beep(1320,.08),W(14,'camera'),.07)
for i_ in range(9): add(fx,ping(1800+i_*110),S(15)+.05+i_*.06,.045)
add(fx,beep(1320,.1),W(15,'measures')+.15,.09); add(fx,servo(.5,220,560),W(15,'one')-.05,.1); add(fx,clank(700),W(15,'one')+.62,.16); add(fx,servo(.5,380,300),W(15,'weight')-.1,.08); add(fx,servo(.5,220,560),W(15,'other')-.2,.1); add(fx,clank(660),W(15,'other')+.6,.18)
d=S(17)-.08-(S(16)-.15)-.1
for k in range(3): u=S(16)-.2+d/3*k; add(fx,servo(d/6,240+40*k,520+60*k),u,.085); add(fx,clank(640+60*k),u+d/6,.13); add(fx,servo(d/6,240+40*k,520+60*k),u+d/6,.07); add(fx,clank(600+60*k),u+d/3,.13)
add(fx,ding(988),S(17)-.2,.07); t0=S(17)-.08+.15; d=(S(18)-.12-(S(17)-.08)-.3)/2.6
for k in range(3):
    b=t0+d*(k+.6)
    if b<S(18)-.1: add(fx,thud(50),b,.85); add(fx,clank(240+k*30),b,.5); add(fx,rattle(.6,16),b,.12)
add(fx,whoosh(.35),S(18)-.05,.25); add(fx,spring(),S(18)+.3,.12); add(fx,servo(.5,520,300),S(18)+.25,.07); add(fx,servo(.5,300,520),S(18)+.75,.07)
d=(S(20)-.12-(S(19)-.1)-.25)/3
for k in range(3): u=S(19)-.1+d*k; add(fx,servo(d*.45,480,260),u,.08); add(fx,thud(120),u+d*.45,.14); add(fx,spring(.4),u+d*.5,.06); add(fx,servo(d*.4,440,250),u+d*.55,.06)
tada(S(20)); add(fx,servo(.5,520,200),S(20),.06)
for k in range(8): add(fx,servo(.3,260+30*k,480+30*k),S(21)-.3+k*.39,.05); add(fx,clank(600+40*k),S(21)-.3+k*.39+.3,.07)
tada(E(21)+.15,(67,74,79,83)); add(fx,whoosh(.35),E(21)+.02,.3)
o=mus*.62+fx; k=int(.8*SR); o[-k:]*=np.linspace(1,0,k); sf.write(sys.argv[2],(np.tanh(o*1.1)*.45).astype(np.float32),SR)
