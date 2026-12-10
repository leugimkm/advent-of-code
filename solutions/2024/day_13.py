from re import findall


def _parse(data):
    return [
        tuple(map(int, findall(r"\d+", "".join(s))))
        for s in (b.split("\n") for b in "\n".join(data).split("\n\n"))
    ]


def f(ax, ay, bx, by, px, py):
    for i in range(101):
        for j in range(101):
            if ax * i + bx * j == px and ay * i + by * j == py:
                return i * 3 + j
    return float("inf")


def part_one(data):
    return sum(f(*a) for a in _parse(data) if f(*a) != float("inf"))


def part_two(data):
    bs, t = _parse(data), 0
    for ax, ay, bx, by, px, py in bs:
        px += 1e13
        py += 1e13
        ca = (px * by - py * bx) / (ax * by - ay * bx)
        cb = (px - ax * ca) / bx
        if ca % 1 == cb % 1 == 0:
            t += int(ca * 3 + cb)
    return t
