from sub import *
from scipy.ndimage import uniform_filter,gaussian_filter1d
dst=cwd/'outputs'/'Vocal Recovery';dst.mkdir(exist_ok=True)
def box(z,f=5,t=9):return uniform_filter(z,size=(f,t))
def pow2(z):return z.real*z.real+z.imag*z.imag
def proc(ix):
 def st(s):return sg.stft(s,sr,nperseg=3072,noverlap=2560)
 def ist(s):return sg.istft(s,sr,nperseg=3072,noverlap=2560)[1]
 def mid(s):return (s[:,0]+s[:,1])*.5
 def side(s):return (s[:,0]-s[:,1])*.5
 raw=[];clean=[]
 for j,fn in enumerate([mid,side]):
  f,t,X=st(fn(x[ix]));_,_,I=st(fn(e[ix]));_,_,V=st(fn(v[ix]))
  f=f[:,None];t=t[None,:]+ix.start/sr
  I*=np.exp(-2j*np.pi*f*.36/sr)
  # robustly track shared gain in the instrumental-dominant bins
  G=np.interp(f,[0,1800,6000,10000,14000,15800,16600,20000],[.823,.821,.808,.804,.79,.70,.08,0]).astype('f')
  A=I*G;P=pow2(A);U=pow2(V);Q=pow2(X)
  W=P/(P+.0000000001+U*4);W*=1/(1+pow2(X-A)/(P*.18+1e-10))
  C=((X-A)*A.conj()).real
  def adj(w,a,b):return box(C*w,a,b)/(box(P*w,a,b)+2e-10)
  fast=adj(W,101,5);slow=adj(W,13,39)
  step=np.clip(.55*fast+.45*slow,-.26,.15)
  D=X-A*(1+step)
  raw.append(ist(D))
  late=(t>159)&(t<248)
  # retain details present in difference but missing from the first extraction
  err=np.interp(f,[0,200,1300,4000,8500,11500,15000,16600,22000],[.10,.10,.118,.145,.20,.29,.45,.8,1] if not j else [.13,.145,.185,.24,.42,.55,.65,.95,1]).astype('f')
  err=err*np.where(late,1.9,1).astype('f')
  R=pow2(D);noise=err**2*(.55*P+.45*box(P,7,5))+box(P,61,3)*.0015+2e-11
  trust=R/(R+2.6*noise)
  trust=.58*trust+.42*box(R)/(box(R)+2.6*box(noise)+1e-10)
  known=U/(U+.12*Q+1e-10)
  valid=.52*known+.48*box(U)/(box(U)+.13*box(Q)+1e-10)
  gate=np.sqrt(np.minimum(1,1.25*valid))
  amt=(.18+.68*trust)*np.where(late,.42,1).astype('f')
  broad=(.08+.92*gate) if j==0 else (.045+.955*gate)
  # preserve sibilants and voice tails while suppressing noncoherent codec noise
  win=gate+(1-gate)*trust*trust*np.where(late,.08,.56 if j==0 else .36).astype('f')
  agree=np.minimum(1,np.sqrt((R+noise)/(U+.0000000001))*1.18)
  out=(1-amt)*V*(.33+.67*agree)+amt*D*win
  out*=np.interp(f,[0,50,80,115,145,15000,16300,17800],[0,0,.24,.92,1,1,.62,0]).astype('f')
  clean.append(ist(out))
 def stereo(a):return np.stack([a[0]+a[1],a[0]-a[1]],1)[:ix.stop-ix.start]
 return stereo(raw),stereo(clean)
def run():
 result=np.zeros_like(x);diff=result.copy()
 for start in range(0,len(x),sr*20):
  lo=max(start-2*sr,0);end=min(start+20*sr,len(x));hi=min(len(x),end+2*sr)
  a,b=proc(slice(lo,hi))
  result[start:end]=b[start-lo:end-lo];diff[start:end]=a[start-lo:end-lo]
 for p,q in [(1.8,139.15),(180.93,242.36),(264.7,317.25)]:
  i=round(p*sr);k=round(q*sr);w=int(sr*.32)
  result[i-w:i]*=np.linspace(0,1,w)[:,None];result[k:k+w]*=np.linspace(1,0,w)[:,None]
  if p==1.8:result[:i-w]=0
  else:result[prev:i-w]=0
  prev=k+w
 result[prev:]=0
 sf.write(cwd/'rec.wav',result,sr,subtype='FLOAT');sf.write(cwd/'diff.wav',diff,sr,subtype='FLOAT')
 print(abs(result).max(),abs(diff).max())
if __name__=='__main__':run()
