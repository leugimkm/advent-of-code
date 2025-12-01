def _parse(data):
    return [(x[0], int(x[1:])) for x in data]


def _f(n, x, d):
    return (n - x) % 100 if d == "L" else (n + x) % 100


def _g(n, d):
    return (n % 100 if d == "L" else (100 - n) % 100) or 100


def part_one(data):
    c, n = 0, 50
    for d, x in _parse(data):
        n = _f(n, x, d)
        c += n == 0
    return c


def part_two(data):
    c, n = 0, 50
    for d, x in _parse(data):
        t = _g(n, d)
        if x >= t:
            c += 1 + (x - t) // 100
        n = _f(n, x, d)
    return c
