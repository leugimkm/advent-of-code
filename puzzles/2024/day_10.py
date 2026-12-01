from collections import deque


def _f(g, r, c, w=False):
    q, s, t = deque([(r, c)]), {(r, c): 1} if w else {(r, c)}, 0
    while q:
        cr, cc = q.popleft()
        if g[cr][cc] == 9:
            t += s[(cr, cc)] if w else 1
        for nr, nc in [(cr - 1, cc), (cr, cc + 1), (cr + 1, cc), (cr, cc - 1)]:
            if nr < 0 or nc < 0 or nr >= len(g) or nc >= len(g[0]):
                continue
            if g[nr][nc] != g[cr][cc] + 1:
                continue
            if w:
                if (nr, nc) in s:
                    s[(nr, nc)] += s[(cr, cc)]
                else:
                    s[(nr, nc)] = s[(cr, cc)]
                    q.append((nr, nc))
            else:
                if (nr, nc) not in s:
                    s.add((nr, nc))
                    q.append((nr, nc))
    return t


def _g(g, w):
    g = [[int(x) for x in s.strip()] for s in g]
    return sum(
        _f(g, r, c, w)
        for r, c in [
            (r, c) for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == 0
        ]
    )


def part_one(data):
    return _g(data, False)


def part_two(data):
    return _g(data, True)
