

import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
file = next(os.scandir('/input')).path
for line in re.split('\d+ \d+\n', open(file).read())[1:]:
        d = line.find('\n') + 1
        rows = d*"#" + line + d*"#"
        start = rows.find("E")
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in (node + d, node - d, node - 1, node + 1):
                if rows[nxt] > "#" and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find("S")], file = open(file.replace('in', 'out'), 'a'))