DIRS = L, R, U, D = -1, 1, -1000, 1000


def _parse(data):
    C = [ch.split() for ch in "\n".join(data).split('Room "')[1:]]
    n = len(C[0][1]) if C else 0
    g = lambda M: {
        c + r * D: x for r, l in enumerate(M) for c, x in enumerate(l) if x != "#"
    }
    return {k[0]: g(ls[:n]) for k, *ls in C}, {k[0]: g(ls[n:]) for k, *ls in C}, n


def _f(G, O, S, d):
    V, Q = {}, [(O[d], d, 0)]
    for p, h, w in Q:
        if (p, h) not in V:
            V[p, h] = w
            Q.extend(
                (p + e, -e, w + c) for e, c in S.get(G.get(p), {}).get(h, {}).items()
            )
    return {e: V[p + e, -e] for e, p in O.items() if (p + e, -e) in V}


def part_one(data, k=9):
    A, B, n = _parse(data)
    O = {d: n // 2 * (R + D + d) for d in DIRS}
    S = {".": {d: {e: 1 for e in DIRS if e != d} for d in DIRS}}
    for G in [B] + [A] * k:
        S = {r: {d: _f(G[r], O, S, d) for d in DIRS} for r in G}
    return S["T"][L][R] - 1


def part_two(data):
    return None
