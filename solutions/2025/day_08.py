from collections import defaultdict


def _parse(data):
    d = [tuple(map(int, s.split(","))) for s in data]
    t = [
        ((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2, i, j)
        for i, (x1, y1, z1) in enumerate(d)
        for j, (x2, y2, z2) in enumerate(d)
        if i > j
    ]
    return d, sorted(t), {i: i for i in range(len(d))}


def _f(u, x):
    if u[x] != x:
        u[x] = _f(u, u[x])
    return u[x]


def part_one(data):
    d, t, u = _parse(data)
    s = defaultdict(int)
    for _, i, j in t[: 10 if len(d) <= 20 else 1000]:
        u[_f(u, i)] = _f(u, j)
    for x in range(len(d)):
        s[_f(u, x)] += 1
    S = sorted(s.values())
    return S[-1] * S[-2] * S[-3]


def part_two(data):
    d, t, u = _parse(data)
    c = 0
    for _, i, j in t:
        if _f(u, i) != _f(u, j):
            c += 1
            if c == len(d) - 1:
                return d[i][0] * d[j][0]
            u[_f(u, i)] = _f(u, j)
