from sep import *
x=take('x');v=take('v');e=np.zeros_like(x);e[59766:59766+len(take('e'))]=take('e')
if __name__=='__main__':
 d=x-.82*e
 for t in (2,10,16,24,31,39,48,57,65,85,102,127,140,151,174,183,193,211,221,240,250,265,280,300):
  s=slice(t*sr,(t+6)*sr);print(t,*['%.1f'%db(rms(a[s])) for a in (x,e,v,d,d-v)],'%.3f'%np.corrcoef(v[s].flatten(),d[s].flatten())[0,1])
 sf.write(cwd/'sub.wav',d,sr,subtype='FLOAT')
 for t in (3,40,67,144,186,215):
  s=slice(t*sr,(t+6)*sr);r=x[s]-v[s];a=e[s]
  for mat in [lambda x:x.mean(1),lambda x:x[:,0]-x[:,1]]:
   f,c=sg.csd(mat(a),mat(r),sr,nperseg=2048);_,p=sg.welch(mat(a),sr,nperseg=2048)
   print(t,' '.join('%.2f/%d'%(abs(z),np.angle(z,deg=True)) for l,h in zip([20,120,350,900,2200,5000,9000,13000],[120,350,900,2200,5000,9000,13000,16000]) if (z:=sum(c[(f>=l)&(f<h)])/sum(p[(f>=l)&(f<h)]))))
