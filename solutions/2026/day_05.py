from collections import deque


def _f(v, b):
    t = b[1:-1]
    if t[0] in "/*":
        k = int(t[1:])
        return v // k if t[0] == "/" else v * k
    if len(t) == 1:
        return v * 10 + int(t)
    if t == "oct":
        return int(f"{v:o}")
    if "->" in t:
        a, c = t.split("->")
        return int(str(v).replace(a, c))
    return v // 10


def _g(data):
    B = data[0].split()
    Q, p, q = deque([(0, 0)]), set(), set()
    while Q:
        d, v = Q.popleft()
        if v not in q:
            p |= {v} if d <= 3 else set()
            q.add(v)
            Q.extend((d + 1, y) for b in B if (y := _f(v, b)) < 10000)
    return sum(p), sum(q)


def part_one(data):
    return _g(data)[0]


def part_two(data):
    return _g(data)[1]
