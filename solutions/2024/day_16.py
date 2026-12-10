import heapq
from collections import deque


def f(g):
    return next(
        (r, c) for r, row in enumerate(g) for c, ch in enumerate(row) if ch == "S"
    )


def h(d, w=True):
    g = [list(s) for s in d]
    sr, sc = f(g)
    es = set()
    pq, lc, bt, bc = [(0, sr, sc, 0, 1)], {(sr, sc, 0, 1): 0}, {}, float("inf")
    while pq:
        cs, r, c, dr, dc = heapq.heappop(pq)
        if cs > lc[(r, c, dr, dc)]:
            continue
        if g[r][c] == "E":
            if cs >= bc:
                break
            bc = cs
            es.add((r, c, dr, dc))
            if w:
                return cs
        for ncs, nr, nc, ndr, ndc in [
            (cs + 1, r + dr, c + dc, dr, dc),
            (cs + 1000, r, c, dc, -dr),
            (cs + 1000, r, c, -dc, dr),
        ]:
            lw = lc.get((nr, nc, ndr, ndc), float("inf"))
            if g[nr][nc] != "#" and ncs <= lw:
                bt[(nr, nc, ndr, ndc)] = bt.get((nr, nc, ndr, ndc), set())
                if ncs < lw:
                    bt[(nr, nc, ndr, ndc)] = set()
                bt[(nr, nc, ndr, ndc)].add((r, c, dr, dc))
                lc[(nr, nc, ndr, ndc)] = ncs
                heapq.heappush(pq, (ncs, nr, nc, ndr, ndc))
    if w:
        return bc
    ss, sn = deque(es), set(es)
    while ss:
        k = ss.popleft()
        [ss.append(l) for l in bt.get(k, []) if l not in sn and not sn.add(l)]
    return len({(r, c) for r, c, _, _ in sn})


def part_one(data):
    return h(data)


def part_two(data):
    return h(data, w=False)
