import re, glob
for b in re.split(' \d+\n',open(f:=glob.glob('/input/*')[0]).read())[1:]:
 n=b.find('\n')+1;g='#'*n+b+'#'*n;s=[g.find('S')];d={s[0]:0}
 for x in s:
  for y in x-1,x+1,x-n,x+n:
   if g[y]>'#'and y not in d:s+=[y];d[y]=d[x]+1
 print(d.get(g.find('E'),-1),file=open('/output/'+f[7:-2]+'out','a'))