from fl import *
emp=events(fl/'Data/Templates/Empty/Empty.flp')
insts=[es[s:s+42] for s in (41,119,161,203,245,287,329,371,413)]
def rgb(c):return int.from_bytes(bytes.fromhex(c),'little')
def makechan(source,idx,name,color,vol=10000,pan=6400,mix=0,fpath=None,st=None):
 ev=insts[source]
 d={64:idx,203:z(name),128:rgb(color),219:p('<II',pan,vol)+dict(ev)[219][8:],22:mix,0:1,145:0 if source==6 else 1}
 if st:d[213]=st
 if fpath:d[196]=z(str(fpath))
 return [(a,d.get(a,x)) for a,x in ev]
def note(ch,pos,dur,key,vel=90):return p('<IHHIHH8B',int(pos),16384,ch,int(dur),key,0,120,0,64,0,64,vel,128,128)
def clip(idx,track,pos,dur,muted=False,offset=-1,end=-1,au=False):
 return p('<IHHIHHHHIii',pos,20480,idx if au else idx+20480,dur,499-track,0,120,32832 if muted else 64,0x80806440,offset,end)
def project(f,channels,patterns,clips,tracks,tempo=64000,title='It Has Begun',markers=[],ppq=96,beats=4,steps=4,mixer=None):
 d={200:emp[4][1],156:tempo,9:1,67:1,17:beats,18:steps,194:z(title),231:z('Audio')}
 o=[(a,d.get(a,x)) for a,x in es[:24]]+[es[25]]
 for i,(name,col,notes) in enumerate(patterns):o.extend([(65,i+1),(224,b''.join(notes))])
 o+=es[38:41]
 for j,ch in enumerate(channels):
  o+=ch
  if j==0:
   for i,(name,col,_) in enumerate(patterns):
    o.extend([(65,i+1),(193,z(name)),(150,rgb(col))]+es[86:89])
 o+=es[455:458]+[(233,b''.join(sorted(clips,key=lambda c:uf('<I',c)[0])))]
 for pos,name in markers:o.extend([(148,pos),(33,4),(34,4),(205,z(name))])
 for i in range(500):
  x=emp[72+i][1]
  if i<len(tracks):
   name,col=tracks[i];x=x[:4]+bytes.fromhex(col)+x[7:13]+p('<f',.93)+x[17:]
   o.extend([(238,x),(239,z(name))])
  else:o.append((238,x))
 o+=es[962:968]
 mc=-1
 for a,x in emp[577:]:
  if a==236:
   mc+=1
   if mixer and mc<=len(mixer):
    nam,color=mixer[mc-1] if mc else ('Master','546879')
    o.extend([(149,rgb(color)),(204,z(nam))])
  o.append((a,x))
 write(Path(f),o,len(channels),ppq)
