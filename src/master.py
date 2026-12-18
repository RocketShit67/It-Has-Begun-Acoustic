from verify import *
import pyloudnorm as pyln
def master(y,backing=False):
 y=filt(y,27,'high')
 y=bell(bell(bell(bell(y,119,.84,1.35),340,.77,-1.2),2500,.63,.36),9400,.75,1.35)
 # a little more air once the foreground voice steps back
 air=curve(y,[(0,1.1),(3,.8),(4,0),(39,0),(40,1.2),(48,1.55),(59,1.75),(60,1.2)])-y
 y+=filt(air,2300,'high',1)
 y=stereo(y,.035 if not backing else .045,1.096)
 y=comp(y,-22,1.32,.27,882,6)
 meter=pyln.Meter(sr)
 lu=meter.integrated_loudness(y)
 y*=a((-14 if backing else -13.1)-lu)
 y=.95*np.tanh(y*.6/.95)/.6
 # stereo-linked 2.5 ms lookahead and a two-stage gain recovery
 bound=float(a(-1.32))
 peak=maximum_filter1d(abs(y).max(axis=1),size=289,origin=-24)
 reduction=np.maximum(0,1-bound/np.maximum(peak,1e-6))
 lat=sg.lfilter([1-np.exp(-1/(.035*sr))],[1,-np.exp(-1/(.035*sr))],reduction)
 soft=np.maximum(lat,maximum_filter1d(reduction,size=265,origin=110))
 g=1-uniform_filter1d(soft,size=201)
 print('gain',db(g.min()),(g<.99).mean(),flush=True)
 y*=g[:,None]
 print('loudness before, after',lu,meter.integrated_loudness(y),'peak',db(abs(y).max()),flush=True)
 return y
def render():
 for i in [0,1]:
  y=fromdisk(i==0)
  z=master(y,i==1)
  sections(z)
  name=here/('It Has Begun - Acoustic'+(' (Instrumental)' if i else '')+'.wav')
  sf.write(name,z,sr,subtype='PCM_24')
  if i==0:subprocess.run([ff,'-v','error','-y','-i',str(name),'-c:a','libmp3lame','-b:a','320k','-metadata','title=It Has Begun (Acoustic Rearrangement)','-metadata','album=Chamber Acoustic','-metadata','artist=STARSET / fan arrangement',str(name.with_suffix('.mp3'))],check=True)
if __name__=='__main__':render()
