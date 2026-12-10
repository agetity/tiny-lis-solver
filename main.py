o=open
from bisect import*
from os import*
n=listdir('/input')[0]
a=map(int,o('/input/'+n).read().split())
w=o('/output/'+n[:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):x=next(a);j=bisect_left(t,x);t[j:j+1]=[x]
 print(len(t),file=w)