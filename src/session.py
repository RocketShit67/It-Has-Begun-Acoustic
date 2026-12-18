from produce import *
from buss import *
import mido
titles=['Close Grand','Steel guitar','Nylon guitar','Low strings','Chamber strings','Viola motif','Acoustic bass','Kick, rim, toms','Egg shaker','Swells','Instrument room','Lead vocal','Vocalise','Vocal space']
palette=cols[:9]+['6973A3','497C92','C5828E','A56F88','895B7C']
labels=list(zip(titles,palette))
total=65*bar; headroom=-6.5
markers=[(b*bar,n) for b,n in S[:-1]]
def ac(i,j,mixer):
 return makechan(6,j,titles[i],palette[i],mix=mixer,fpath=names[i]+'.wav')
def au(i,tr):
 return clip(i,tr,0,total,au=True)[:24]+p('<ff',-1,-1)
def mixfl():
 order=[11,12,13]+list(range(11))
 chans=[ac(i,j,j+1) for j,i in enumerate(order)]
 tr=[labels[i] for i in order]
 project(ses/'01 - It Has Begun - Mix.flp',chans,[],[au(i,i) for i in range(len(chans))],tr,ppq=ppq,title='It Has Begun  /  Chamber Acoustic  /  Mix',markers=markers,mixer=tr)
def editfl():
 chans=[];pats=[];clips=[];tr=[]
 # Mixer gains start conservatively. Channel defaults remain individually adjustable.
 gainDB=[-3.25,-5,-2,-6.8,-3.5,-1,6,-.5,-10,-10]
 pan=[-.09,-.29,.34,.19,-.16,.22,0,0,.26,.34]
 for i in range(10):
  vol=round(10000*10**(gainDB[i]/55.0))
  chans.append(channel(i,i,vol,6400+round(5200*pan[i]),min(i,8)+4))
 tr+=[labels[11],labels[12],labels[13]]+labels[:11]
 for i in (11,12,13,9,10):
  row=tr.index(labels[i]);clips.append(au(len(chans),row));chans.append(ac(i,len(chans),row+1))
 for (b,section),(n,_) in zip(S,S[1:]):
  for j in range(9):
   I=[j] if j!=8 else [8,9]
   notes=[(pos,pn(i,pos-b*bar,ln,key,vel,i)) for i in I for pos,key,ln,vel in E[i] if b*bar<=pos<n*bar]
   if not notes:continue
   pats.append((titles[j]+'  /  '+section,palette[j],[x for pos,x in sorted(notes)]))
   length=(min(n,65)-b)*bar
   clips.append(clip(len(pats),j+3,b*bar,length,offset=0,end=length))
 project(ses/'02 - It Has Begun - Score.flp',chans,pats,clips,tr,ppq=ppq,title='It Has Begun  /  Chamber Acoustic  /  Score',markers=markers,mixer=tr)
 print('patterns',len(pats),'clips',len(clips),'notes',sum(len(p[2]) for p in pats))
def midi():
 f=mido.MidiFile(type=1,ticks_per_beat=ppq)
 t=mido.MidiTrack();f.tracks.append(t)
 t.name='It Has Begun - Chamber Acoustic'
 t.extend([mido.MetaMessage('time_signature',numerator=4,denominator=4),mido.MetaMessage('key_signature',key='Dm'),mido.MetaMessage('set_tempo',tempo=937500)])
 lst=0
 for tick,text in markers:
  t.append(mido.MetaMessage('marker',text=text,time=tick-lst));lst=tick
 t.append(mido.MetaMessage('end_of_track',time=total-lst))
 for i,e in enumerate(E):
  t=mido.MidiTrack();f.tracks.append(t)
  t.name=partnames[i]
  ch=i if i<7 else 9
  if i<7:t.append(mido.Message('program_change',program=[0,25,24,42,48,41,32][i],channel=ch))
  ev=[]
  for pos,key,ln,vel in e:
   k=[82,70][i-8] if i>=8 else key
   ev.extend([(pos,k,vel),(pos+ln,k,0)])
  lst=0
  for tick,k,vel in sorted(ev):
   t.append(mido.Message('note_on' if vel else 'note_off',note=k,velocity=vel,time=tick-lst,channel=ch));lst=tick
 f.save(ses/'It Has Begun - Acoustic.mid')
def printstems():
 for i,n in enumerate(names):
  y=readf(i)*a(levels[i]+headroom)
  if i==1:
   y=stereo(y,.08,1.1)
   y=curve(y,[(0,0),(3.8,0),(4,1.2),(7.7,1.35),(8,.7),(12,.35),(14,.1),(20,.85),(27,.6),(30,.2),(39,0),(44,-.75),(48,-.4),(52,0)])
  if i==10:y*=a(-.35)
  if i==11:
   y=bell(bell(bell(y,260,.85,.85),2650,.83,-1.5),7800,.79,-1.05)
   y=curve(y,[(0,-2.05),(8,-2.05),(12,-1.05),(14,-.4),(19.9,-.35),(20.3,-1.88),(24,-1.45),(27,-.8),(30,-.3),(36,-.28),(38,.18)])
  if i==13:y=stereo(y,0,1.09)*a(.5)
  if i==6:y*=a(.45)
  if i==5:y=bell(y,1730,.86,-1.25)
  if i==7:y=bell(y,2600,.67,1.85)
  if i==8:y*=a(-.75)
  if i in (0,1,2,5):y=curve(y,[(0,1),(3,.8),(4,1.6),(7.7,1.55),(8,.7),(12,0),(20,.3),(22,0),(39,0),(40,1.1),(43,.52),(44,1.45),(47.9,1.5),(48,.3),(52,.5),(60,.3),(64,1)])
  sf.write(ses/(n+'.wav'),y,sr,subtype='PCM_24')
if __name__=='__main__':
 if 'print' in sys.argv:printstems()
 mixfl();editfl();midi()
