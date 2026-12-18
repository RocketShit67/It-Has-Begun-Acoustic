from master import *
import voice,mix
dest=here/'Vocal Recovery'
voice.orig=sf.read(cwd/'rec.wav',dtype='float32')[0]
sf.write(dest/'01 - Vocals - Recovered.wav',voice.orig,sr,subtype='PCM_24')
sf.write(dest/'02 - Instrumental Subtraction.wav',sf.read(cwd/'diff.wav',dtype='float32')[0],sr,subtype='PCM_24')
def printv(i,y):
 y[-sample(1.35):]*=np.linspace(1,0,sample(1.35),dtype='f')[:,None]**1.25
 y*=a(levels[i]+headroom)
 if i==11:
  y=bell(bell(bell(y,260,.85,.85),2650,.83,-1.5),7800,.79,-1.05)
  y=curve(y,[(0,-2.05),(8,-2.05),(12,-1.05),(14,-.4),(19.9,-.35),(20.3,-1.88),(24,-1.45),(27,-.8),(30,-.3),(36,-.28),(38,.18)])
 if i==12:y*=a(.85)
 if i==13:y=stereo(y,0,1.09)*a(.5)
 sf.write(ses/(names[i]+' V2.wav'),y,sr,subtype='PCM_24')
voice.save=printv
voice.vocal()
ev=events(ses/'01 - It Has Begun - Mix.flp')
mapping={n+'.wav':n+' V2.wav' for n in names[11:]}
new=[(k,z(mapping.get(t(b),t(b))) if k==196 else b) for k,b in ev]
write(ses/'03 - It Has Begun - Vocals V2.flp',new,14,ppq)
y=blank()
for k,b in new:
 if k==196:y+=sf.read(ses/t(b),dtype='float32')[0]
sf.write(cwd/'newbus.wav',y,sr,subtype='FLOAT')
sf.write(dest/'03 - Acoustic - Vocals V2.wav',master(y),sr,subtype='PCM_24')
