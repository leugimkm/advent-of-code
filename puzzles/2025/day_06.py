def _parse(data):
    return list(zip(*[s.split() for s in data]))


def part_one(data):
    return sum(eval(s.join(x)) for *x, s in _parse(data))


def part_two(data):
    t = [[]]
    for s in list(zip(*[s.rstrip("\n") for s in data])):
        t.append([]) if set(s) == {" "} else t[-1].append(s)
    return sum(eval(g[0][-1].join("".join(c[:-1]) for c in g)) for g in t if g)
