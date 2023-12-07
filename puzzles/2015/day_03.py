

def _parse(data):
    return data[0]


def _f(c, p):
    return {
        "<": (p[0] + 1, p[1]),
        ">": (p[0] - 1, p[1]),
        "^": (p[0], p[1] + 1),
        "v": (p[0], p[1] - 1),
    }[c]


def _g(h, p):
    if p in h:
        h[p] += 1
    else:
        h[p] = 1


def part_one(data):
    x = y = 0
    h = {}
    _g(h, (x, y))
    for c in _parse(data):
        x, y = _f(c, (x, y))
        _g(h, (x, y))
    return len(h)


def part_two(data):
    x = y = 0
    a = b = 0
    h = {}
    _g(h, (x, y))
    _g(h, (a, b))
    m = True
    for c in _parse(data):
        if m:
            x, y = _f(c, (x, y))
            _g(h, (x, y))
            m = False
        else:
            a, b = _f(c, (a, b))
            _g(h, (a, b))
            m = True
    return len(h)
