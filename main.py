import re, glob
for b in re.split('\d+ \d+\n',open(f:=glob.glob('/input/*')[0]).read())[1:]:
 n=b.find('\n')+1;g='#'*n+'#'.join(b.split())+'#'*n
 s=[g.find('S')];d={s[0]:0}
 for u in s:
  for v in u-1,u+1,u-n,u+n:
   if g[v]!='#'and v not in d:s+=[v];d[v]=d[u]+1
 print(d.get(g.find('E'),-1),file=open('/output/'+f[7:-2]+'out','a'))