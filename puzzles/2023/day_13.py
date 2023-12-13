from itertools import groupby


def _parse(data):
    return [list(g) for k, g in groupby(data, lambda x: x == "") if not k]


def _f(d):
    for r in range(1, len(d)):
        a = d[:r][::-1]
        b = d[r:]   
        if a[:len(b)] == b[:len(a)]:
            return r
    return 0


def _g(d):
    for r in range(1, len(d)):
        a = d[:r][::-1]
        b = d[r:]
        if (sum(sum(
            0 if a == b else 1 for a, b in zip(x, y))
            for x, y in zip(a, b)) == 1
        ):
            return r
    return 0


def _h(d, f):
    return sum(f(s) * 100 + f(list(zip(*s))) for s in d)


def part_one(data):
    return _h(_parse(data), _f)


def part_two(data):
    return _h(_parse(data), _g)
