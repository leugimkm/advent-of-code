def _parse(data):
    return list(zip(*[s.split() for s in data]))


def part_one(data):
    return sum(eval(s.join(x)) for *x, s in _parse(data))


def part_two(data):
    cols = list(zip(*[s.rstrip("\n") for s in data]))
    t = [[]]
    for c in cols:
        t.append([]) if set(c) == {" "} else t[-1].append(c)
    return sum(eval(g[0][-1].join("".join(c[:-1]) for c in g)) for g in t if g)
