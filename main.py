import os,bisect as B
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
o=open(f'/output/{f[:-2]}out','w')
for _ in[0]*next(d):
 b=[]
 for x in map(next,[d]*next(d)):
  j=B.bisect_left(b,x);b[j:j+1]=x,
 print(len(b),file=o)