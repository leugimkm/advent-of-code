from collections import deque
from functools import cache
from itertools import product


def f(k):
    p, s = (
        {
            k[r][c]: (r, c)
            for r in range(len(k))
            for c in range(len(k[r]))
            if k[r][c] is not None
        },
        {},
    )
    for x, xv in p.items():
        for y in p:
            if x == y:
                s[(x, y)] = ["A"]
                continue
            ps, q, o = [], deque([(xv, "")]), float("inf")
            while q:
                (r, c), m = q.popleft()
                for nr, nc, nm in [
                    (r - 1, c, "^"),
                    (r + 1, c, "v"),
                    (r, c - 1, "<"),
                    (r, c + 1, ">"),
                ]:
                    if nr < 0 or nc < 0 or nr >= len(k) or nc >= len(k[0]):
                        continue
                    if k[nr][nc] is None:
                        continue
                    if k[nr][nc] == y:
                        if o < len(m) + 1:
                            break
                        o = len(m) + 1
                        ps.append(m + nm + "A")
                    else:
                        q.append(((nr, nc), m + nm))
                else:
                    continue
                break
            s[(x, y)] = ps
    return s


def g(st, s):
    return ["".join(x) for x in product(*[s[(x, y)] for x, y in zip("A" + st, st)])]


def f_(data, depth=2, t=0):
    k = [["7", "8", "9"], ["4", "5", "6"], ["1", "2", "3"], [None, "0", "A"]]
    dk = [[None, "^", "A"], ["<", "v", ">"]]
    ns, ds = f(k), f(dk)
    dl = {k: len(v[0]) for k, v in ds.items()}

    @cache
    def h(sq, d=depth):
        if d == 1:
            return sum(dl[(x, y)] for x, y in zip("A" + sq, sq))
        return sum(min(h(ss, d - 1) for ss in ds[(x, y)]) for x, y in zip("A" + sq, sq))

    return sum(min(map(h, g(l, ns))) * int(l[:-1]) for l in data)


def part_one(data):
    return f_(data, 2)


def part_two(data):
    return f_(data, 25)
