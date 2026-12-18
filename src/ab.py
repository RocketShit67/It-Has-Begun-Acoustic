from a import *
dest=cwd/'outputs'/'Vocal Recovery'
sr=44100
clips=[]
for st in (4,41,108,214):
 for f in (voc,dest/'01 - Vocals - Recovered.wav'):
  y=sf.read(f,start=sr*st,frames=sr*5,dtype='float32')[0]
  y*=.108/rms(y)
  r=np.linspace(0,1,1000)[:,None];y[:1000]*=r;y[-1000:]*=r[::-1]
  clips.extend([y,np.zeros((int(.36*sr),2),'f')])
w=np.concatenate(clips);sf.write(cwd/'compare.wav',w*.9/np.max(abs(w)),sr,subtype='PCM_24')
subprocess.run([ff,'-v','error','-y','-i',str(cwd/'compare.wav'),'-b:a','320k',str(dest/'04 - A Old - B Recovered.mp3')],check=True)
for f in dest.glob('*.wav'):
 y,r=sf.read(f,dtype='float32');print(f,len(y)/r,db(abs(y).max()))
