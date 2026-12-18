from mix import *
orig=sf.read(voc,dtype='float32')[0]
def partvox(b,sec,length,pre,tail):
 x=blank();t=sample(b)-round(sr*pre);o=round(sr*(sec-pre));n=round(sr*(pre+length+tail))
 x[t:t+n]=orig[o:o+n]
 x[t:t+round(sr*pre)]*=np.linspace(0,1,round(sr*pre),dtype='f')[:,None]
 x[t+n-round(sr*tail):t+n]*=np.linspace(1,0,round(sr*tail),dtype='f')[:,None]
 return x
def soften(y):
 hf=filt(y,5200,'high');low=filt(y,3700)
 gr=np.minimum(0,(-30-db(env(hf)))*.65)
 gr=np.maximum(-8,gaussian_filter1d(gr,1.3));return y+gain(hf,10**(gr/20)-1)
def vocal():
 x=partvox(4,1.354,137.23,1.02,1.25)
 x=curve(x,[(0,3.8),(4,4),(7,3.7),(8,2.1),(12,2.0),(13.74,2),(13.98,-.6),(14.03,-1.7),(16,-1.2),(19,-1.4),(19.9,-1.2),(20.12,1.25),(24,.7),(28,1.45),(29.77,1.8),(30,-1.5),(35,-1.4),(36,-.9),(39,-.75),(40,1.2)])
 x=stereo(x,0,.92)
 x=bell(bell(bell(filt(x,90,'high'),620,1.1,-1.55),1260,1.0,-.8),4400,.7,1.95)
 x=soften(x);x=comp(x,-21.5,2.65,.18)*a(2.4)
 x=filt(x,16700)
 save(11,x)
 y=partvox(44,181.354,60,.55,1.36)
 y=stereo(filt(filt(y,158,'high'),8950),0,1.27)
 y=bell(bell(y,800,1,-1.4),3200,.95,1.8)
 y=comp(y,-24,2.1,.22)*a(1.7)
 y=curve(y,[(0,-4),(44,-3),(48,-1.6),(51,-.9),(55,-.7),(59,-.3),(60,-1),(61,-7)])
 save(12,y)
 # separate wet stem keeps the instrumental free of vocal spill
 vs=x+y
 z=verb(x,2.4,48,-21,115,238,8000)+verb(y,3.45,39,-16.5,117,185,7200)
 z+=verb(vs,.58,15,-26.5,18,240,9000)
 echoes=curve(x,[(0,-7),(4,-4),(11,-6),(13.31,-3),(14,-7),(17,-8),(19.2,-4),(20,-1),(21,-6),(29,-4),(30,-8),(36,-5),(39,-3),(40,0)])
 echoes=filt(filt(echoes,330,'high'),3900)
 z+=stereo(send(echoes,468.75,-17),-.77,.2)+stereo(send(echoes,703.125,-21),.84,.5)+send(echoes,937.5,-25)
 save(13,z)
if __name__=='__main__':vocal()
