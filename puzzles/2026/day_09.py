from collections import deque
from itertools import combinations

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))
M = {
    frozenset({(-1, 0), (1, 0)}): "|",
    frozenset({(0, -1), (0, 1)}): "-",
    frozenset({(1, 0), (0, 1)}): "F",
    frozenset({(1, 0), (0, -1)}): "7",
    frozenset({(-1, 0), (0, 1)}): "L",
    frozenset({(-1, 0), (0, -1)}): "J",
}
IM = {v: tuple(k) for k, v in M.items()}
OK = {(ch, -dr, -dc) for k, ch in M.items() for dr, dc in k}
W = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def _f(G, Q=None):
    R, C = len(G), len(G[0])
    Q = deque(
        Q
        if Q is not None
        else [(r, c) for r in range(R) for c in range(C) if G[r][c] == "."]
    )
    ch = set()
    while Q:
        r, c = Q.popleft()
        if not (0 <= r < R and 0 <= c < C) or G[r][c] != ".":
            continue
        df, ps = [], []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C:
                v = G[nr][nc]
                if v == ".":
                    ps.append((dr, dc))
                elif (v, dr, dc) in OK:
                    df.append((dr, dc))
        if len(df) > 2 or len(df) + len(ps) < 2:
            for mr, mc in ch:
                G[mr][mc] = "."
            return None
        ds = df if len(df) == 2 else (df + ps if len(df) + len(ps) == 2 else None)
        if ds is not None:
            p = M.get(frozenset(ds))
            if p is None:
                for mr, mc in ch:
                    G[mr][mc] = "."
                return None
            G[r][c] = p
            ch.add((r, c))
            for dr, dc in DIRS:
                Q.append((r + dr, c + dc))
    return ch


def _g(G, r, c):
    S, cr, cc = set(), r, c
    while (cr, cc) not in S:
        v = G[cr][cc]
        if v not in IM:
            return S, False
        S.add((cr, cc))
        d1, d2 = IM[v]
        n1 = (cr + d1[0], cc + d1[1])
        cr, cc = n1 if n1 not in S else (cr + d2[0], cc + d2[1])
    return S, True


def _h(G, ch, ex):
    seen = set()
    for r, c in ch:
        if (r, c) not in seen and G[r][c] in IM:
            S, ok = _g(G, r, c)
            seen |= S
            if ok:
                return len(S) == ex
    return None


def _k(G, ex):
    r0, c0 = next(
        (r, c) for r in range(len(G)) for c in range(len(G[0])) if G[r][c] != "#"
    )
    st = [(r0, c0, set(), None, None)]
    while st:
        r, c, S, md, opts = st[-1]
        if md is not None:
            for mr, mc in md:
                G[mr][mc] = "."
            st[-1] = (r, c, S, None, opts)

        if opts is None:
            while G[r][c] in IM:
                S.add((r, c))
                d1, d2 = IM[G[r][c]]
                n1 = (r + d1[0], c + d1[1])
                nx = n1 if n1 not in S else (r + d2[0], c + d2[1])
                if nx in S:
                    return len(S) == ex and (r0, c0) in {n1, (r + d2[0], c + d2[1])}
                r, c = nx

            if G[r][c] != ".":
                st.pop()
                continue

            inc = [
                (dr, dc)
                for dr, dc in DIRS
                if (r + dr, c + dc) in S
                and (G[r + dr][c + dc] == "." or (G[r + dr][c + dc], dr, dc) in OK)
            ]
            out = [
                (dr, dc)
                for dr, dc in DIRS
                if 0 <= r + dr < len(G)
                and 0 <= c + dc < len(G[0])
                and (r + dr, c + dc) not in S
                and (G[r + dr][c + dc] == "." or (G[r + dr][c + dc], dr, dc) in OK)
            ]
            if len(inc) != 1 or not out:
                st.pop()
                continue

            opts = [(inc[0], d) for d in out]
            st[-1] = (r, c, S, None, opts)

        if not opts:
            st.pop()
            continue

        d1, d2 = opts.pop()
        G[r][c] = M[frozenset({d1, d2})]
        st[-1] = (r, c, S, {(r, c)}, opts)

        pr = _f(G, [(r + dr, c + dc) for dr, dc in DIRS])
        if pr is None:
            continue
        md = {(r, c)} | pr
        st[-1] = (r, c, S, md, opts)

        vd = _h(G, md, ex)
        if vd is True:
            return True
        if vd is None:
            st.append((r + d2[0], c + d2[1], set(S) | {(r, c)}, None, None))

    return False


def _sc(G):
    return sum(
        W.get(ch, 0) * (1 + r + 1000 * c)
        for r, row in enumerate(G)
        for c, ch in enumerate(row)
    )


def _parse(data):
    lines = data if isinstance(data, list) else data.strip().splitlines()
    G = [list(row) for row in lines]
    return G, sum(ch != "#" for row in G for ch in row)


def part_one(data):
    G, _ = _parse(data)
    _f(G)
    return _sc(G)


def part_two(data):
    G, ex = _parse(data)
    _f(G)
    R, C = len(G), len(G[0])
    while True:
        pg = False
        for r in range(R):
            for c in range(C):
                if G[r][c] != ".":
                    continue
                ps = [
                    (dr, dc)
                    for dr, dc in DIRS
                    if 0 <= r + dr < R
                    and 0 <= c + dc < C
                    and (G[r + dr][c + dc] == "." or (G[r + dr][c + dc], dr, dc) in OK)
                ]
                vp = []
                for e1, e2 in combinations(ps, 2):
                    G[r][c] = M[frozenset({e1, e2})]
                    pr = _f(G, [(r + dr, c + dc) for dr, dc in DIRS])
                    if pr is not None:
                        md = {(r, c)} | pr
                        if _h(G, md, ex) is not False:
                            vp.append(G[r][c])
                        for mr, mc in md:
                            G[mr][mc] = "."
                    else:
                        G[r][c] = "."
                if len(vp) == 1:
                    G[r][c] = vp[0]
                    _f(G, [(r + dr, c + dc) for dr, dc in DIRS])
                    pg = True
        if not pg:
            break
    _k(G, ex)
    return _sc(G)
