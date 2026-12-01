from functools import cache


def _parse(d):
    l, r = [s.split("\n") for s in "\n".join(d).split("\n\n")]
    return l[0].split(", "), r


@cache
def f(d, p, m_):
    if d == "":
        return True, 1
    t = 0
    for i in range(min(len(d), m_) + 1):
        if d[:i] in p:
            w, k = f(d[i:], p, m_)
            if w:
                t += k
    return t > 0, t


def part_one(data):
    p, d = _parse(data)
    return sum(1 for x in d if f(x, tuple(p), max(map(len, p)))[0])


def part_two(data):
    p, d = _parse(data)
    return sum(f(x, tuple(p), max(map(len, p)))[1] for x in d)
