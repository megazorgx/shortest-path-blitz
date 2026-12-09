import os
from heapq import heappush, heappop


def solve() -> None:
    names = os.listdir("/input")
    stem = names[0][:-3]
    with open("/input/" + names[0], "rb") as f:
        data = list(map(int, f.read().split()))
    n, m, q = data[0], data[1], data[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[data[i]].append((data[i + 1], data[i + 2]))
        i += 3
    by_source = {}
    for idx in range(q):
        s, t = data[i], data[i + 1]
        i += 2
        if s in by_source:
            by_source[s].append((t, idx))
        else:
            by_source[s] = [(t, idx)]
    ans = [-1] * q
    if m == 0:
        for s, targets in by_source.items():
            for t, idx in targets:
                if t == s:
                    ans[idx] = 0
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + stem + ".out", "w") as f:
            f.write("\n".join(map(str, ans)))
            if q:
                f.write("\n")
        return
    inf = float("inf")
    for s, targets in by_source.items():
        remaining = {}
        for t, idx in targets:
            if t == s:
                ans[idx] = 0
            elif t in remaining:
                remaining[t].append(idx)
            else:
                remaining[t] = [idx]
        if not remaining:
            continue
        dist = [inf] * n
        dist[s] = 0
        heap = [(0, s)]
        left = len(remaining)
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            hit = remaining.pop(u, None)
            if hit is not None:
                for idx in hit:
                    ans[idx] = d
                left -= 1
                if left == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        if q:
            f.write("\n")


solve()
