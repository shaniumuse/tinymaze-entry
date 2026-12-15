import re, glob
for rows in re.split("\d+ \d+\n", open(glob.glob("/input/*")[0]).read())[1:]:
    dist = [-1] * len(rows)
    queue = [rows.find("E")]
    dist[rows.find("E")] = 0
    for node in queue:
        for nxt in node + 1, node - 1, node - rows.find("\n") - 1, node + rows.find("\n") + 1:
            if nxt in range(len(rows)) and rows[nxt] > "#" and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[rows.find("S")], file = open(glob.glob("/input/*")[0].replace("in", "out"), "a"))
