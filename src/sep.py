from a import *
F=[src/'06 - [E] It Has Begun.mp3',src/'06 - [O] It Has Begun.mp3',song];sr=44100
def decode():
 for i,f in zip('xeov',[F[-1],*F[:2],voc]):
  y=read(f,sr,n=2);print(i,f,len(y)/sr);np.save(cwd/i,y)
def take(i):return np.load(cwd/(i+'.npy'),mmap_mode='r')
if __name__=='__main__':
 decode()
 x=take('x')-take('v')
 for i in 'eo':
  y=take(i)
  for t in (3,10,20,33,40,47,54,66,79,93,105,117,129,145,157,175,185,210,231,247,270,296):
   r=x[t*sr:(t+4)*sr].mean(1);s=y[max(0,t-4)*sr:(t+8)*sr].mean(1)
   c=sg.correlate(s,r,'valid');k=np.argmax(abs(c));u=s[k:k+len(r)];print(i,t,k-min(t,4)*sr,round(float(c[k]/np.linalg.norm(r)/np.linalg.norm(u)),3),round(float(c[k]/np.sum(u*u)),3))
