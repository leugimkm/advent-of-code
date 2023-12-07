
DX = (0, 1, 0, -1)
DY = (-1, 0, 1, 0)


def _parse(data):
    return data[0].split(", ")


def part_one(data):
    data = _parse(data)
    d, x, y  = 0, 0, 0
    for s in data:
        if s[0] == "L":
            d = (d + 3) % 4
        else:
            d = (d + 1) % 4
        m = int(s[1:])
        x += DX[d] * m
        y += DY[d] * m
    return abs(x) + abs(y)


def part_two(data):
    data = _parse(data)
    d, x, y  = 0, 0, 0
    ss = set()
    for s in data:
        if s[0] == "L":
            d = (d + 3) % 4
        else:
            d = (d + 1) % 4
        m = int(s[1:])
        for _ in range(m):
            x += DX[d]
            y += DY[d]
            if (x, y) in ss:
                return abs(x) + abs(y)
            ss.add((x, y))
    return abs(x) + abs(y)
