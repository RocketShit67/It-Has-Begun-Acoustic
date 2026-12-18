from build import *
def dw(s):return dict(events(next((fl/'Data/Patches/Packs/Instruments').rglob(s+'.fst'))))[213]
def samp(idx,nm,col,name,vol=10000,pan=6400,mix=0):
 cs=makechan(6,idx,nm,col,vol,pan,mix,'%FLStudioFactoryData%\\Data\\Patches\\Packs\\Drums\\Percussion\\'+name+'.wav')
 return [(a,{21:0,145:1,215:dict(emp[27:68])[215],143:3}.get(a,x)) for a,x in cs]
