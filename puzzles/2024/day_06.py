def _f(m):
    for r in range(len(m)):
        for c in range(len(m[0])):
            if m[r][c] == "^":
                return r, c


def _g(g, r, c):
    rs, cs, dr, dc = len(g), len(g[0]), -1, 0
    while True:
        yield r, c, dr, dc
        if r + dr < 0 or r + dr >= rs or c + dc < 0 or c + dc >= cs:
            break
        if g[r + dr][c + dc] == "#":
            dr, dc = dc, -dr
        else:
            r += dr
            c += dc


def _h(g, r, c):
    seen = set()
    for v in _g(g, r, c):
        if v in seen:
            return True
        seen.add(v)
    return False


def part_one(data):
    return len(set((r, c) for r, c, *_ in _g(data, *_f(data))))


def part_two(data):
    g, (_r, _c), t = [list(_) for _ in data], _f(data), 0
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] != ".":
                continue
            g[r][c] = "#"
            if _h(g, _r, _c):
                t += 1
            g[r][c] = "."
    return t
