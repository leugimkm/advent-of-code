from collections import defaultdict
from math import prod


def _bfs(G, ss):
    Q, D = list(ss), {s: 0 for s in ss}
    for u in Q:
        Q += [v for v in G[u] if v not in D and not D.update({v: D[u] + 1})]
    return D


def _astar(G, D, rs):
    h = lambda rs: max(D[r] for r in rs)
    f = h(rs)
    S, B = set(), defaultdict(list, {f: [rs]})
    while h(rs):
        while not B[f]:
            f += 1
        rs = B[f].pop()
        if rs in S:
            continue
        S.add(rs)
        g = f - h(rs) + 1
        for nr in zip(*(G[r] for r in rs)):
            if nr not in S:
                B[g + h(nr)].append(nr)
    return f


def _parse(data):
    R = []
    for blk in "\n".join(data).strip().split("\n\n"):
        M = {
            x + y * 1j: c
            for x, row in enumerate(blk.splitlines())
            for y, c in enumerate(row)
            if c != "#"
        }
        G = {p: [p + d if p + d in M else p for d in (-1, 1, -1j, 1j)] for p in M}
        ss = [p for p, c in M.items() if c == "S"]
        rs = tuple(p for p, c in M.items() if c == "@")
        R.append((G, _bfs(G, ss), rs))
    return R


def part_one(data):
    return prod(sum(D[r] for r in rs) for _, D, rs in _parse(data))


def part_two(data):
    return prod(_astar(G, D, rs) for G, D, rs in _parse(data))
