def _f(m):
    return {
        c: [(i, j) for i, r in enumerate(m) for j, k in enumerate(r) if k == c]
        for r in m
        for c in r
        if c != "."
    }


def part_one(data):
    g, s = _f(data), set()
    for v in g.values():
        for (r1, c1), (r2, c2) in [
            (v[i], v[j]) for i in range(len(v)) for j in range(i + 1, len(v))
        ]:
            s.update({(2 * r1 - r2, 2 * c1 - c2), (2 * r2 - r1, 2 * c2 - c1)})
    return len({(r, c) for r, c in s if 0 <= r < len(data) and 0 <= c < len(data[0])})


def part_two(data):
    g, s = _f(data), set()
    for v in g.values():
        for (r1, c1), (r2, c2) in [
            (v[i], v[j]) for i in range(len(v)) for j in range(len(v)) if i != j
        ]:
            dr, dc, r, c = r2 - r1, c2 - c1, r1, c1
            while 0 <= r < len(data) and 0 <= c < len(data[0]):
                s.add((r, c))
                r += dr
                c += dc
    return len(s)
