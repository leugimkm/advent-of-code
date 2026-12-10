def _parse(d, w=False):
    e = {"#": "##", "O": "[]", ".": "..", "@": "@."}
    t, b = [s.split("\n") for s in "\n".join(d).split("\n\n")]
    if not w:
        return [list(s) for s in t], "".join(b)
    return [list("".join(e[c] for c in s)) for s in t], "".join(b)


def f(g):
    return next(
        (r, c) for r, row in enumerate(g) for c, ch in enumerate(row) if ch == "@"
    )


def h(g, s):
    return sum(
        100 * r + c for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == s
    )


def part_one(data):
    g, ms = _parse(data)
    r, c = f(g)
    for m in ms:
        dr = {"^": -1, "v": 1}.get(m, 0)
        dc = {"<": -1, ">": 1}.get(m, 0)
        ts = [(r, c)]
        cr = r
        cc = c
        go = True
        while True:
            cr += dr
            cc += dc
            c_ = g[cr][cc]
            if c_ == "#":
                go = False
                break
            if c_ == "O":
                ts.append((cr, cc))
            if c_ == ".":
                break
        if not go:
            continue
        g[r][c] = "."
        g[r + dr][c + dc] = "@"
        for br, bc in ts[1:]:
            g[br + dr][bc + dc] = "O"
        r += dr
        c += dc
    return h(g, "O")


def part_two(data):
    g, ms = _parse(data, True)
    r, c = f(g)
    for m in ms:
        dr = {"^": -1, "v": 1}.get(m, 0)
        dc = {"<": -1, ">": 1}.get(m, 0)
        ts = [(r, c)]
        go = True
        for cr, cc in ts:
            nr = cr + dr
            nc = cc + dc
            if (nr, nc) in ts:
                continue
            c_ = g[nr][nc]
            if c_ == "#":
                go = False
                break
            if c_ == "[":
                ts.append((nr, nc))
                ts.append((nr, nc + 1))
            if c_ == "]":
                ts.append((nr, nc))
                ts.append((nr, nc - 1))
        if not go:
            continue
        g_ = [list(r) for r in g]
        g[r][c] = "."
        g[r + dr][c + dc] = "@"
        for br, bc in set(ts[1:]):
            g[br][bc] = "."
        for br, bc in set(ts[1:]):
            g[br + dr][bc + dc] = g_[br][bc]
        r += dr
        c += dc
    return h(g, "[")
