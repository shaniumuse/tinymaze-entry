import heapq
import math
import os
import sys

def solve(text: str) -> int:
    size = len(text.split("\n")[1]) + 1
    data = text + "#" * size
    start = data.find("E")
    goal = data.find("S")
    best = {start: 0}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > best.get(node, math.inf):
            continue
        for nxt in (node - 1, node + 1, node - size, node + size):
            nd = d + 1
            if data[nxt] > "#" and nd < best.get(nxt, math.inf):
                best[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return best.get(goal, -1)

for name in os.listdir("/input"):
    sys.stdout = open("/output/" + name[:-2] + "out", "w")
    for text in open("/input/" + name).read().split(" ")[1:]:
        print(solve(text))
