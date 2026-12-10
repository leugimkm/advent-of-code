from collections import defaultdict


def f(d):
    cs = defaultdict(set)
    for x, y in (s.strip().split("-") for s in d):
        cs[x].add(y)
        cs[y].add(x)
    return cs


def g(n, r, cs, ss):
    k = tuple(sorted(r))
    if k in ss:
        return
    ss.add(k)
    for nb in cs[n]:
        if nb not in r and all(nb in cs[q] for q in r):
            g(nb, r | {nb}, cs, ss)


def part_one(d, ch="t"):
    cs = f(d)
    return len(
        [
            s
            for s in {
                tuple(sorted([x, y, z]))
                for x in cs
                for y in cs[x]
                for z in cs[y]
                if x != z and x in cs[z]
            }
            if any(cn.startswith(ch) for cn in s)
        ]
    )


def part_two(data):
    cs, ss = f(data), set()
    for x in cs:
        g(x, {x}, cs, ss)
    return ",".join(sorted(max(ss, key=len)))
