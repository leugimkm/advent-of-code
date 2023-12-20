
T = {">": int.__gt__, "<": int.__lt__}


def _parse(data):
    t, tt = [], []
    for line in data:
        if line != "":
            tt.append(line)
        if line == "":
            t.append(tt)
            tt = []
    t.append(tt)
    return t


def _f(a):
    w = {}
    for line in a:
        n, r = line[:-1].split("{")
        rules = r.split(",")
        w[n] = ([], rules.pop())
        for rule in rules:
            c, t = rule.split(":")
            k = c[0]
            cmp = c[1]
            n_ = int(c[2:])
            w[n][0].append((k, cmp, n_, t))
    return w, r


def _g(w, r, i, n="in"):
    if n == "R":
        return False
    if n == "A":
        return True
    r, fb = w[n]
    for k, c, n, t in r:
        if T[c](i[k], n):
            return _g(w, r, i, t)
    return _g(w, r, i, fb)


def _h(w, r, rs, n="in"):
    if n == "R":
        return 0
    if n == "A":
        p = 1
        for lo, hi in rs.values():
            p *= hi - lo + 1
        return p
    r, fb = w[n]
    _t = 0
    for k, c, n, t in r:
        lo, hi = rs[k]
        if c == "<":
            T = (lo, min(n - 1, hi))
            F = (max(n, lo), hi)
        else:
            T = (max(n + 1, lo), hi)
            F = (lo, min(n, hi))
        if T[0] <= T[1]:
            copy = dict(rs)
            copy[k] = T
            _t += _h(w, r, copy, t)
        if F[0] <= F[1]:
            rs = dict(rs)
            rs[k] = F
        else:
            break
    else:
        _t += _h(w, r, rs, fb)
    return _t


def part_one(data):
    a, b = _parse(data)
    w, r = _f(a)
    _t = 0
    for line in b:
        i = {}
        for s in line[1:-1].split(","):
            ch, n = s.split("=")
            i[ch] = int(n)
        if _g(w, r, i):
            _t += sum(i.values())
    return _t


def part_two(data):
    a, b = _parse(data)
    w, r = _f(a)
    _t = _h(w, r, {k: (1, 4_000) for k in "xmas"})
    return _t
