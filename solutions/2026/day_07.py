from fractions import Fraction as F


def _parse(data):
    E = []
    for s in data:
        W = s.split()
        if "at" in W:
            E.append(({W[0]: 1}, tuple(map(int, W[-1].split(",")))))
        elif "from" in W:
            E.append(({W[0]: 1, W[-1]: -1}, tuple(map(int, W[2].split(",")))))
        else:
            E.append(({W[0]: -2, W[3]: 1, W[-1]: 1}, (0, 0)))
    return E


def _g(E, t):
    if t not in (V := sorted(set().union(*(c for c, _ in E)))):
        return None
    I, n = {u: i for i, u in enumerate(V)}, len(V)
    M = [[F(c.get(v, 0)) for v in V] + [F(x), F(y)] for c, (x, y) in E]
    P, i = [], 0
    for j in range(n):
        if (p := next((k for k in range(len(P), len(M)) if M[k][j]), None)) is not None:
            i = len(P)
            M[i], M[p] = M[p], M[i]
            M[i] = [a / M[i][j] for a in M[i]]
            for k in range(len(M)):
                if k != i and M[k][j]:
                    M[k] = [a - M[k][j] * b for a, b in zip(M[k], M[i])]
            P.append(j)
    if any(not any(r[:-2]) and any(r[-2:]) for r in M) or I[t] not in P:
        return
    r = M[P.index(I[t])]
    return (
        None
        if any(r[j] for j in range(n) if j not in P)
        else (round(r[-2]), round(r[-1]))
    )


def _f(data, t):
    E, G = _parse(data), {}
    for c, _ in E:
        for u in c:
            G.setdefault(u, set()).update(c)
    Q, S = [t], {t}
    for u in Q:
        Q += [v for v in G.get(u, ()) if v not in S and not S.add(v)]
    if (pt := _g([(c, b) for c, b in E if any(u in S for u in c)], t)) is not None:
        return "{},{}".format(*pt)


def part_one(data):
    return _f(data, "SHOVEL")


def part_two(data):
    return _f(data, "X")
