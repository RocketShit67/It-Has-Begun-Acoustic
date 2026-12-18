from mix import *
levels=[-1.6,-.65,1.8,.85,-.8,1.35,1.8,1,1.1,-.8,-7.7,.3,1,-1.7]
def sumtracks(start,stop):
 y=blank()
 for i in range(start,stop):y+=readf(i)*a(levels[i])
 return y
def sections(y,vox=None):
 from score import S
 for (b,n),(c,_) in zip(S,S[1:]):
  t=y[sample(b):sample(c)];m=t.mean(axis=1);s=t[:,0]-m
  print('%2d %-17s'%(b,n),'P%.1f M%.1f S%.1f LR%.1f'%(db(abs(t).max()),db(rms(m)),db(rms(s)/rms(m)),db(rms(t[:,0])/rms(t[:,1]))), ('V %.1f'%(db(rms(vox[sample(b):sample(c)])))) if vox is not None else '')
