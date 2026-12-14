from glob import glob
f,=glob('/input/*')
t=open(f).read().split()
o=open('/output/'+f[7:-2]+'out','w')
i=1
while i<len(t):
 r,c=map(int,t[i:i+2]);w=c+1
 g='#'*w+'#'.join(t[i+2:i+r+2])+'#'*w;i+=r+2
 d={g.find('S'):0};q=[*d]
 for u in q:
  for v in u-1,u+1,u-w,u+w:
   if v not in d and g[v]!='#':d[v]=d[u]+1;q+=[v]
 print(d.get(g.find('E'),-1),file=o)
