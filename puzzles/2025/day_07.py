from collections import deque
from functools import cache


def _parse(data):
    g = [list(s) for s in data]
    S = [(r, c) for r, i in enumerate(g) for c, j in enumerate(i) if j == "S"]
    return g, S[0]


def _f(g):
    @cache
    def _g(r, c):
        if r >= len(g):
            return 1
        if g[r][c] in ".S":
            return _g(r + 1, c)
        if g[r][c] == "^":
            return _g(r, c - 1) + _g(r, c + 1)
        return 0

    return _g


def part_one(data):
    g, S = _parse(data)
    q, s, t = deque([S]), set(), 0
    while q:
        r, c = q.popleft()
        if (r, c) in s:
            continue
        s.add((r, c))
        if r + 1 == len(g):
            continue
        if g[r + 1][c] == "^":
            q.extend([(r + 1, c - 1), (r + 1, c + 1)])
            t += 1
        else:
            q.append((r + 1, c))
    return t


def part_two(data):
    g, S = _parse(data)
    return _f(g)(*S)
