import os
from bisect import*
a=os.listdir(p:='/input/')[0]
f=open(f'/output/{a[:-3]}.out','w')
s=map(int,open(p+a).read().split())
for _ in[0]*next(s):
 d=[]
 for _ in[0]*next(s):
  j=bisect_left(d,x:=next(s));d[j:j+1]=x,
 print(len(d),file=f)
