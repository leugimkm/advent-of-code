

def _parse(d, w=False):
    l, k = [], []
    for s in [s.split("\n") for s in "\n".join(d).split("\n\n")]:
        g = list(zip(*s))
        if g[0][0] == "#":
            l.append([r.count("#") - 1 for r in g] if not w else sum(g, ()))
        else:
            k.append([r.count("#") - 1 for r in g] if not w else sum(g, ()))
    return l, k


def part_one(d):
    l, k = _parse(d)
    return sum(all(x + y <= 5 for x, y in zip(a, b)) for a in l for b in k)


def part_two(d):
    l, k = _parse(d, True)
    return sum(any(x == y == "#" for x, y in zip(a, b)) for a in l for b in k)
