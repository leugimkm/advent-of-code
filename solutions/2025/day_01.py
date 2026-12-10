def _parse(data):
    return [int(s.replace("L", "-").replace("R", "")) for s in data]


def part_one(data):
    c, n = 0, 50
    for x in _parse(data):
        n = (n + x) % 100
        c += n == 0
    return c


def part_two(data):
    c, n = 0, 50
    for x in _parse(data):
        t = ((-n if x > 0 else n) % 100) or 100
        if abs(x) >= t:
            c += 1 + (abs(x) - t) // 100
        n = (n + x) % 100
    return c
