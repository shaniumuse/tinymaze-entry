import re, glob
p = glob.glob('/input/*')[0]; o = open(p.replace('in', 'out'), 'w')
for b in re.split('\d+ \d+\n', open(p).read())[1:]:
    g = b + '#' * 101; w = g.find('\n') + 1; q = [g.find('E')]; d = {q[0]: 0}
    for x in q:
        for y in x - 1, x + 1, x - w, x + w:
            if g[y] > '#' and y not in d: d[y] = d[x] + 1; q += [y]
    print(d.get(g.find('S'), -1), file=o)