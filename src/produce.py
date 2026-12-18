import fl
from score import *
def channel(i,j,vol=10000,pan=6400,insert=None):
 mix=insert if insert!=None else j+1
 if i>=8:return samp(j,partnames[i],cols[i],['FPC Egg 1','FPC Egg 2'][i-8],vol,pan,mix)
 return makechan([7,8,7,2,5,2,1,3][i],j,partnames[i],cols[i],vol,pan,mix,st=(dw('Acoustic') if i==6 else dw('Classical Acoustic') if i==2 else None))
def pn(ch,pos,length,key,vel,i):return note(ch,pos,length,key+24*(i==6),vel)
if __name__=='__main__':
 od=cwd/'bounce';od.mkdir(exist_ok=True)
 for k in range(9):
  I=[k] if k!=8 else [8,9]
  channels=[channel(i,j) for j,i in enumerate(I)]
  trks=[(partnames[i],cols[i]) for i in I]
  ns=sorted([(pos,pn(j,pos,ln,key,vel,i)) for j,i in enumerate(I) for pos,key,ln,vel in E[i]])
  project(od/(str(k)+'.flp'),channels,[(partnames[k],cols[k],[n for pos,n in ns])],[clip(1,0,0,dur*bar,offset=0,end=dur*bar)],trks,ppq=ppq)
