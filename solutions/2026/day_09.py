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


def _rs(G, cs):
    for r, c in cs or ():
        G[r][c] = "."


def _nb(G, r, c, op=True):
    R, C = len(G), len(G[0])
    return [
        (dr, dc)
        for dr, dc in DIRS
        if 0 <= r + dr < R
        and 0 <= c + dc < C
        and ((op and G[r + dr][c + dc] == ".") or (G[r + dr][c + dc], dr, dc) in OK)
    ]


def _f(G, Q=None):
    R, C = len(G), len(G[0])
    Q = (
        list(Q)
        if Q is not None
        else [(r, c) for r in range(R) for c in range(C) if G[r][c] == "."]
    )
    ch = set()
    for r, c in Q:
        if not (0 <= r < R and 0 <= c < C) or G[r][c] != ".":
            continue
        df, ps = _nb(G, r, c, False), _nb(G, r, c, True)
        if len(df) > 2 or len(ps) < 2:
            _rs(G, ch)
            return None
        ds = df if len(df) == 2 else (ps if len(ps) == 2 else None)
        if ds is not None:
            G[r][c] = M[frozenset(ds)]
            ch.add((r, c))
            Q += [(r + dr, c + dc) for dr, dc in DIRS]
    return ch


def _put(G, r, c, p):
    G[r][c] = p
    pr = _f(G, [(r + dr, c + dc) for dr, dc in DIRS])
    if pr is None:
        G[r][c] = "."
        return None
    return {(r, c)} | pr


def _nx(G, r, c, S):
    d1, d2 = IM[G[r][c]]
    n1 = (r + d1[0], c + d1[1])
    return n1 if n1 not in S else (r + d2[0], c + d2[1])


def _g(G, r, c):
    S = set()
    while (r, c) not in S:
        if G[r][c] not in IM:
            return S, False
        S.add((r, c))
        r, c = _nx(G, r, c, S)
    return S, True


def _h(G, ch, ex):
    sn = set()
    for r, c in ch:
        if (r, c) not in sn and G[r][c] in IM:
            S, ok = _g(G, r, c)
            sn |= S
            if ok:
                return len(S) == ex
    return None


def _k(G, ex):
    r0, c0 = next(
        (r, c) for r in range(len(G)) for c in range(len(G[0])) if G[r][c] != "#"
    )
    st: list[tuple] = [(r0, c0, set(), None, None)]
    while st:
        r, c, S, md, opts = st[-1]
        _rs(G, md)
        if opts is None:
            while G[r][c] in IM:
                S.add((r, c))
                nx = _nx(G, r, c, S)
                if nx in S:
                    return len(S) == ex and nx == (r0, c0)
                r, c = nx
            ps = _nb(G, r, c) if G[r][c] == "." else []
            inc = [d for d in ps if (r + d[0], c + d[1]) in S]
            out = [d for d in ps if (r + d[0], c + d[1]) not in S]
            if len(inc) != 1 or not out:
                st.pop()
                continue
            opts = [(inc[0], d) for d in out]
        if not opts:
            st.pop()
            continue
        d1, d2 = opts.pop()
        md = _put(G, r, c, M[frozenset({d1, d2})])
        st[-1] = (r, c, S, md, opts)
        if md is not None:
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
    G = [
        list(row)
        for row in (data if isinstance(data, list) else data.strip().splitlines())
    ]
    return G, sum(ch != "#" for row in G for ch in row)


def part_one(data):
    G, _ = _parse(data)
    _f(G)
    return _sc(G)


def part_two(data):
    G, ex = _parse(data)
    _f(G)
    while True:
        pg = False
        for r in range(len(G)):
            for c in range(len(G[0])):
                if G[r][c] != ".":
                    continue
                vp = []
                for e1, e2 in combinations(_nb(G, r, c), 2):
                    p = M[frozenset({e1, e2})]
                    md = _put(G, r, c, p)
                    if md is not None:
                        if _h(G, md, ex) is not False:
                            vp.append(p)
                        _rs(G, md)
                if len(vp) == 1:
                    _put(G, r, c, vp[0])
                    pg = True
        if not pg:
            break
    _k(G, ex)
    return _sc(G)
