import os,bisect
i=os.listdir('/input')[0]
d=map(int,open('/input/'+i).read().split())
w=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(d):
 b=[]
 for _ in[0]*next(d):x=next(d);j=bisect.bisect_left(b,x);b[j:j+1]=[x]
 print(len(b),file=w)
