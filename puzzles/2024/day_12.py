from collections import deque


def g(_r):
    return sum(
        4
        - sum(
            (nr, nc) in _r
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c - 1), (r, c + 1)]
        )
        for r, c in _r
    )


def h(_r):
    es = {}
    for r, c in _r:
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if (nr, nc) in _r:
                continue
            er = (r + nr) / 2
            ec = (c + nc) / 2
            es[(er, ec)] = (er - r, ec - c)
    s, t = set(), 0
    for e, d in es.items():
        if e in s:
            continue
        s.add(e)
        t += 1
        er, ec = e
        if er % 1 == 0:
            for dr in [-1, 1]:
                cr = er + dr
                while es.get((cr, ec)) == d:
                    s.add((cr, ec))
                    cr += dr
        else:
            for dc in [-1, 1]:
                cc = ec + dc
                while es.get((er, cc)) == d:
                    s.add((er, cc))
                    cc += dc
    return t


def f(data):
    g, _rs, s = [list(l.strip()) for l in data], [], set()
    for r in range(len(g)):
        for c in range(len(g[0])):
            if (r, c) in s:
                continue
            s.add((r, c))
            _r = {(r, c)}
            q = deque([(r, c)])
            _c = g[r][c]
            while q:
                cr, cc = q.popleft()
                for nr, nc in [(cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)]:
                    if nr < 0 or nc < 0 or nr >= len(g) or nc >= len(g[0]):
                        continue
                    if g[nr][nc] != _c:
                        continue
                    if (nr, nc) in _r:
                        continue
                    _r.add((nr, nc))
                    q.append((nr, nc))
            s |= _r
            _rs.append(_r)
    return _rs


def part_one(data):
    return sum(len(r) * g(r) for r in f(data))


def part_two(data):
    return sum(len(r) * h(r) for r in f(data))
