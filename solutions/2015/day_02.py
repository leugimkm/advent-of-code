def _parse(data):
    return [list(map(int, line.split("x"))) for line in data]


def _f(l, w, h):
    return 2 * l * w + 2 * w * h + 2 * h * l


def _g(l, w, h):
    return min(l * w, w * h, h * l)


def _h(xs):
    x, y = sorted(xs)[:2]
    return x * 2 + y * 2


def _prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def part_one(data):
    return sum(_f(x, y, z) + _g(x, y, z) for (x, y, z) in _parse(data))


def part_two(data):
    return sum(_h(xs) + _prod(xs) for xs in _parse(data))
