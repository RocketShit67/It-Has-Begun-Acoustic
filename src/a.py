from fl import *
import numpy as np,subprocess,scipy.signal as sg, soundfile as sf
from imageio_ffmpeg import get_ffmpeg_exe
ff=get_ffmpeg_exe()
def read(f,rate=11025,st=0,dur=380,n=1):
 a=subprocess.check_output([ff,'-v','error','-ss',str(st),'-i',str(f),'-t',str(dur),'-ac',str(n),'-ar',str(rate),'-f','f32le','-'])
 return np.frombuffer(a,'<f4').reshape(-1,n).squeeze()
def hear(samples,f='hear',rate=16000,dur=5):
 a=[]
 for path,sts in samples:
  for st in sts:
   y=read(path,rate,st,dur)
   a.extend([y/(np.abs(y).max()+.001)*.88, np.zeros(rate//5)])
 sf.write(f+'.wav',np.concatenate(a),rate)
def db(x):return 20*np.log10(np.maximum(x,1e-8))
def rms(y,ax=None):return np.sqrt(np.mean(y*y,axis=ax))
voc=src/'Vocalonly.wav'; song=next(src.glob('Starset*.mp3'),src/'Original.mp3')
