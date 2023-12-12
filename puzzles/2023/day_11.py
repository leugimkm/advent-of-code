

def _parse(data):
    er = [r for r, row in enumerate(data) if all(s == "." for s in row)]
    ec = [c for c, col in enumerate(zip(*data)) if all(s == "." for s in col)]
    ps = [(r, c) for r, row in enumerate(data) for c, s in enumerate(row) if s == "#"]
    return ps, er, ec


def _f(data, x):
    ps, er, ec = _parse(data)
    t = 0
    for i, (r1, c1) in enumerate(ps):
        for (r2, c2) in ps[:i]:
            for r in range(min(r1, r2), max(r1, r2)):
                t += x if r in er else 1
            for c in range(min(c1, c2), max(c1, c2)):
                t += x if c in ec else 1
    return t


def part_one(data):
    return _f(data, 2)


def part_two(data):
    return _f(data, 1_000_000)
