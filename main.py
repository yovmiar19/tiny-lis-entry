import os,bisect
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w').write
for _ in[0]*next(d):
 b=[]
 for x in map(next,[d]*next(d)):
  j=bisect.bisect_left(b,x);b[j:j+1]=[x]
 w(f'{len(b)}\n')