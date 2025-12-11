import z3


def _parse(data):
    ms = []
    for s in data:
        ps = s.split()
        ms.append((
            ps[0][1:-1],
            [p for p in ps[1:] if p.startswith("(")],
            [int(x) for x in ps[-1][1:-1].split(",")],
        ))
    return ms


def _f(bs):
    return [sum(1 << x for x in [int(x) for x in b[1:-1].split(",")]) for b in bs]


def part_one(data):
    t = 0
    for g, bs, _ in _parse(data):
        gn, B = sum(1 << i for i, c in enumerate(g) if c == "#"), _f(bs)
        bt = len(B)
        for m in range(1 << len(B)):
            st = pr = 0
            for i in range(len(B)):
                if (m >> i) & 1:
                    st ^= B[i]
                    pr += 1
            if st == gn and pr < bt:
                bt = pr
        t += bt
    return t


def part_two(data):
    t = 0
    for _, bs, js in _parse(data):
        m, n = len(bs), len(js)
        A = [[0] * m for _ in range(n)]
        for j, b in enumerate(bs):
            for x in [int(x) for x in b[1:-1].split(",")]:
                A[x][j] = 1
        X = [z3.Int(f"x{j}") for j in range(m)]
        o = z3.Optimize()
        for j in range(m):
            o.add(X[j] >= 0)
        for i in range(n):
            o.add(z3.Sum([A[i][j] * X[j] for j in range(m)]) == js[i])
        o.minimize(z3.Sum(X))
        assert o.check() == z3.sat
        M = o.model()
        t += sum(int(M[x].as_long()) for x in X)  # type: ignore
    return t
