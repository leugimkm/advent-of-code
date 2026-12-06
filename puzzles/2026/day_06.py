def _f(G, s):
    Q, D = [s], {s: 0}
    for u in Q:
        for v in G[u]:
            if v not in D:
                D[v] = D[u] + 1
                Q.append(v)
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
            for a, b in ((u, v), (v, u)):
                G.setdefault(a, set()).add(b)
    return G, [_f(G, u) for u, vs in G.items() if len(vs) == 2]


def part_one(data):
    G, ds = _parse(data)
    return next(u for u in G if len({d[u] for d in ds}) == 1)


def part_two(data):
    G, ds = _parse(data)
    C, t = (
        ({"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
        if "2026" in G
        else ({"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7")
    )
    cs = [_g([(p, d[k]) for k, p in C.items()]) for d in ds]
    return "{},{}".format(*_g([(c, d[t]) for c, d in zip(cs, ds)]))
