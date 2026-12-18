from a import *
from scipy.ndimage import gaussian_filter1d,maximum_filter1d,uniform_filter1d
from score import E,bar
sr=44100;B=3.75;N=round(B*65*sr)
here=cwd/'outputs';ses=here/'It Has Begun - Sessions';ses.mkdir(parents=True,exist_ok=True)
pre=cwd/'processed';pre.mkdir(exist_ok=True)
names=['01 Close Grand','02 Steel Guitar','03 Nylon Guitar','04 Low Strings','05 Chamber Strings','06 Viola Motif','07 Upright','08 Kit','09 Egg','10 Swells','11 Room','12 Lead','13 Vocalise','14 Vocal Space']
def a(d):return np.float32(10**(d/20))
def blank():return np.zeros((N,2),'f')
def sample(b):return round(sr*b*B)
def filt(y,f,ty='low',order=2):
 return sg.sosfilt(sg.butter(order,f,fs=sr,btype=ty,output='sos').astype('f'),y,axis=0)
def bell(y,f,Q,g):
 A=10**(g/40);w=2*np.pi*f/sr;alpha=np.sin(w)/2/Q;c=-2*np.cos(w)
 z=np.array([[1+alpha*A,c,1-alpha*A,1+alpha/A,c,1-alpha/A]],'d');z/=z[:,3,None]
 return sg.sosfilt(z.astype('f'),y,axis=0)
def stereo(y,balance,width):
 m=.5*(y[:,0]+y[:,1]);d=(y[:,0]-m)*width
 return np.stack(((m+d)*np.sqrt(1-balance),(m-d)*np.sqrt(1+balance)),axis=1).astype('f')
def curve(y,points):
 t=np.arange(0,len(y),441);base=np.interp(t,np.array(points)[:,0]*B*sr,np.array(points)[:,1])
 return y*np.interp(np.arange(len(y)),t,10**(base/20)).astype('f')[:,None]
def env(y,step=441):
 m=len(y)//step;return np.sqrt(np.mean(y[:m*step].reshape(m,-1)**2,axis=1)+1e-14)
def gain(y,g,step=441):
 y*=np.interp(np.arange(len(y)),np.arange(len(g))*step+step//2,g).astype('f')[:,None];return y
def comp(y,thr,ratio,rel=.18,step=220,knee=4):
 e=db(env(y,step));z=e-thr
 gr=(1/ratio-1)*np.where(z<-knee/2,0,np.where(z>knee/2,z,(z+knee/2)**2/(2*knee)))
 gr=np.minimum(gaussian_filter1d(gr,1.8),sg.lfilter([1-np.exp(-step/(rel*sr))],[1,-np.exp(-step/(rel*sr))],gr))
 return gain(y,10**(gr/20),step)
def send(y,ms,dB,swap=False):
 n=int(ms*.001*sr)
 z=np.zeros_like(y);z[n:]=y[:-n,::-1 if swap else 1]*a(dB)
 return z
def verb(y,rt,delay,g,seed,lo=165,hi=7200):
 # early reflections + frequency dependent diffuse field
 gen=np.random.default_rng(seed)
 out=blank()
 for c in range(2):
  t=np.arange(int(rt*sr*1.14))/sr
  z=gen.normal(size=len(t))*np.minimum(1,t/.036)*np.exp(-6.908*t/rt)
  h=filt(z.astype('f'),3500)*.78+z*.22*np.exp(-5*t/rt)
  h=h/np.linalg.norm(h)*.78
  for ms,val in [(2,.35),(10,.26),(26,-.33),(40,.3),(60,.16),(84,-.14)]:
   h[round((ms+gen.uniform(-2,3))*sr/1000)]+=val
  h=filt(filt(h.astype('f'),lo,'high'),hi);n=round((delay+c*3)*.001*sr)
  out[n:,c]=sg.oaconvolve(y[:,c]*.81+y[:,1-c]*.32,h)[:N-n]
 return stereo(out,0,1.16)*a(g)
def save(i,y):
 y[-sample(1.35):]*=np.linspace(1,0,sample(1.35),dtype='f')[:,None]**1.25
 y[:130]*=np.linspace(0,1,130,dtype='f')[:,None]
 assert np.isfinite(y).all()
 print(i, 'peak %.1f rms %.1f'%(db(abs(y).max()),db(rms(y))),flush=True)
 sf.write(pre/(names[i]+'.wav'),y,sr,subtype='FLOAT')
def readf(i):return sf.read(pre/(names[i]+'.wav'),dtype='float32')[0]
def instruments():
 room=blank()
 for i in range(9):
  y=sf.read(cwd/'bounce'/(str(i)+'.wav'),frames=N,dtype='float32')[0]
  y=filt(y,[47,86,98,63,155,100,34,32,2200][i],'high')
  y=stereo(y,[-.06,-.34,.40,.19,-.17,.23,0,0,.33][i],[.74,1.02,.92,.75,.73,.60,0,1,0][i])
  if i==0:
   y=bell(bell(y,360,.74,-2),2100,.56,4.7)
   y=comp(y,-24,1.65)*a(5)
   y=curve(y,[(0,2.4),(3.8,1.9),(4.1,-.4),(11,0),(14,0),(19.8,-.4),(20.3,1.2),(27.5,0),(32,0),(39.5,-1),(40,3.8),(43.6,3),(44,1),(51,0),(59.9,0),(60.1,2.4),(63,4)])
  if i==1:
   y=bell(bell(bell(y,200,1,-2.5),3450,.57,3.4),8100,.7,2.8)
   y=comp(y,-28,2.35,.20)*a(6.6)
   y=curve(y,[(0,-1.7),(3.8,-1.7),(4,1.7),(7.7,1.7),(8,.7),(12,0),(20,0),(24,.3),(29,-.5),(40,-1),(44,.3),(59,-.3)])
  if i==2:
   y=comp(bell(bell(y,250,.91,-2),2400,.62,3.9),-27,1.75)*a(2.4)
   y=curve(y,[(0,1.6),(3.7,1.6),(4,0),(19,0),(25,-1.4),(39,-1.4),(40,1.5),(44,0),(55,-.2),(59,-.5),(60,1.4)])
  if i in (3,4,5):
   y=bell(y,360 if i==3 else 2350,.85,-2.7 if i!=4 else -1.6)
   y=filt(y,6500)
   # bow shape follows the written phrase, not the waveform cycle
   pts=[(0,-6)];level=[.4,4.9,5.7][i-3]
   for pos,key,ln,vel in E[i]:
    x=pos/bar;d=ln/bar
    if d<.18 or x<pts[-1][0]:continue
    amt=RNG.uniform(1,2.7)
    pts.extend([(x,-2.6),(x+.52*d,amt),(x+.87*d,.15),(x+.99*d,-2.1)])
   y=curve(y,pts)*a(level)
   y=curve(y,[(0,-1.5),(4,-2),(8,-2.5),(13,-1),(15,-.5),(19,-1),(20,-2),(28,-1),(34,0),(39,0),(40,3 if i==5 else 0),(43,2 if i==5 else -1),(44,-1),(51,0),(58,1),(60,.7),(64,-2)])
  if i==6:
   y=filt(y,3200)
   y=bell(y,94,1.1,-1.2)
   y=comp(y,-36,2.6,.24)*a(14.5)
   y=.52*np.tanh(y*2.15)
   y=curve(y,[(0,-2),(12,-1),(14,.5),(19,.5),(20,-2),(25,-1.3),(29,0),(39,.4),(48,-1.5),(52,.7),(59,.8)])
  if i==7:
   y=bell(bell(y,120,.72,1.3),2400,.7,3)
   y=comp(y,-29,2.3,.145,110)*a(9)
   y=curve(y,[(0,-.8),(12,-.8),(14,1.9),(19,1.9),(20,-.5),(27,1),(30,0),(39,0),(48,.8),(52,0)])
   y=.61*np.tanh(y/.61)
  if i==8:
   y=filt(y,12000)*a(-4)
   y+=send(y,19,-9,True)
   y=curve(y,[(0,-1),(20,-1),(21,-4),(28,-1),(34,0),(46,-3),(53,.5)])
  room+=filt(y,156,'high')*a([-11,-15,-13,-13,-11,-8,-24,-13,-22][i])
  save(i,y)
 room=verb(room,2.55,27,1,92,155,7800)+verb(room,0.68,6,-3.3,93,185,9000)
 save(10,room)
def atmosphere():
 p=readf(0);g=readf(1);ss=readf(4)
 bed=blank()
 for dest,track,start,ln,v in [(2,p,2,1,-15),(4,g,4,.72,-16),(8,p,8,.49,-18),(12,ss,12,.92,-13),(14,p,14,.91,-12),(20,p,20,.89,-11),(24,g,24,.6,-16),(30,p,30,1.05,-10),(36,ss,36,1.35,-11),(40,p,40,1.06,-11),(44,p,44,.82,-12),(48,g,48,.85,-14),(52,p,52,1.25,-9),(56,ss,56,.71,-11),(60,p,60,1,-12),(63,p,63,1.26,-14)]:
  sl=track[sample(start):sample(start)+sample(ln)][::-1].copy()
  sl*=np.linspace(.01,1,len(sl),dtype='f')[:,None]**.74
  sl[-3600:]*=np.linspace(1,0,3600,dtype='f')[:,None]
  bed[sample(dest)-len(sl):sample(dest)]+=sl*a(v)
 # pitched piano overtones suspended above the phrase ends
 for b in (0,2,19,20,35,40,42,44,52,56,60,63):
  end=sample(b+1.5);z=p[sample(b):end:2].copy()
  z=filt(z,860,'high'); z*=np.hanning(len(z))[:,None]**.5
  pos=sample(b+.1667);bed[pos:pos+len(z)]+=z[:,::-1]*a(-8)
 bed=filt(bed,210,'high')
 bed=verb(bed,4.8,12,2.8,71,180,6300)+bed*.55
 save(9,bed)
RNG=np.random.default_rng(23)
if __name__=='__main__':
 if 'i' in sys.argv:instruments()
 if 'a' in sys.argv:atmosphere()
