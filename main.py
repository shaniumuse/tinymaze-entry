import os
import re
os.chdir(os.getenv('MAKEFUN_INPUT_DIR','/input'))
n,=os.listdir()
a=''
for b in re.split('\d \d+\n',open(n).read())[1:]:
 d=b.index('\n')+1;g=b+d*'#';v={g.index('E'):0};q=[*v]
 for x in q:
  for y in x-1,x+1,x-d,x+d:
   if g[y]>'#'and y not in v:v[y]=v[x]+1;q.append(y)
 a+=f'{v.get(g.index("S"),-1)}\n'
open('../output/'+n[:-2]+'out','w').write(a)