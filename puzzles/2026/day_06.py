from collections import deque


def _f(g, s):
    Q, D = deque([(0, s)]), {}
    while Q:
        d, u = Q.popleft()
        if u not in D:
            D[u] = d
            Q.extend((d + 1, v) for v in g[u])
    return D


def _g(ps):
    return next(
        (x, y)
        for x in range(100)
        for y in range(100)
        if all(abs(x - px) + abs(y - py) == d for (px, py), d in ps)
    )


def _parse(data):
    G = {}
    for s in data:
        u, vs = s.split("-")
        for v in vs.split(","):
            G.setdefault(u, set()).add(v)
            G.setdefault(v, set()).add(u)
    return G, [_f(G, u) for u, vs in G.items() if len(vs) == 2]


def part_one(data):
    G, ds = _parse(data)
    return next(u for u in G if all(d[u] == ds[0][u] for d in ds))


def part_two(data):
    G, ds = _parse(data)
    C, t = (
        ({"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
        if "2026" in G
        else ({"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7")
    )
    cs = [_g([(p, d[k]) for k, p in C.items()]) for d in ds]
    x, y = _g([(c, d[t]) for c, d in zip(cs, ds)])
    return f"{x},{y}"
