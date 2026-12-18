from pathlib import Path
from struct import pack as p,unpack as u,iter_unpack as iu, unpack_from as uf
import re,sys
import os
root=Path(__file__).resolve().parents[1]
cwd=root/'local'/'build'
cwd.mkdir(exist_ok=True,parents=True)
src=root/'local'/'sources'
refs=root/'local'/'references'
fl=Path(os.environ.get('FL_HOME',r'C:\Softwares\FLstudio'))
sys.path.insert(0,str(root/'local'))
def events(f):
 b=f.read_bytes();i=22;ev=[]
 while i<len(b):
  a=b[i]; i+=1
  if a<192:n=1<<(a//64)
  else:
   n=s=0
   while True:
    n|=(b[i]&127)<<s;i+=1;s+=7
    if b[i-1]<128:break
  ev.append((a,b[i:i+n]));i+=n
 assert i==len(b)
 return ev
def v(x):return int.from_bytes(x,'little')
def t(x):return x.decode('utf-16le',errors='replace').rstrip('\0')
def z(s):return (s+'\0').encode('utf-16le')
def emit(a,x):
 b=bytes([a])
 if a>=192:
  n=len(x)
  while n>=128:
   b+=bytes([128|(n&127)]);n>>=7
  b+=bytes([n])
 elif isinstance(x,int):x=x.to_bytes(1<<(a//64),'little')
 return b+x
def write(f,ev,n,ppq=96):
 b=b''.join(emit(a,x) for a,x in ev)
 f.write_bytes(b'FLhd'+p('<IHHH',6,0,n,ppq)+b'FLdt'+p('<I',len(b))+b)
def info(es,mini=False):
 for i,(a,x) in enumerate(es):
  if a==236 and mini:break
  if mini and a not in [64,65,66,67,21,37,156,150,192,193,194,195,196,197,198,201,203,231,238,239,241,244,224,225,252,233,235,147,161,149,99,22,36]:continue
  if a<192:y=v(x)
  elif a==224:
   notes=list(iu('<IHHIHH8B',x))
   y=[(ch, len(ns), min(ns)/96, max(ns)/96) for ch in sorted(set(n[2] for n in notes)) if (ns:=[n[0] for n in notes if n[2]==ch])]
  elif a==233:y=list(iu('<IHHIHHHHIff',x))[:35]
  elif a<222 or a in [231,239,241,252]:y=t(x)[:200]
  else:y=str(len(x))+' '+x[:40].hex()
  print(i,a,y)
es=events(src/'untitled.flp') if (src/'untitled.flp').exists() else []
if __name__=='__main__':
 info(es,True)
