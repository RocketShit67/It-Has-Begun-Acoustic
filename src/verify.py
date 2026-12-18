from session import *
def fromdisk(v=True):
 return sum([sf.read(ses/(n+'.wav'),dtype='float32')[0] for n in names[:14 if v else 11]])
