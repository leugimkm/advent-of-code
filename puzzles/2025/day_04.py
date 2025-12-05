def _parse(data):
    return [list(s) for s in data]


def _f(g, i, j):
    c = 0
    for y in range(max(0, i - 1), min(len(g), i + 2)):
        for x in range(max(0, j - 1), min(len(g[0]), j + 2)):
            if g[y][x] == "@":
                c += 1
    return c


def part_one(data):
    return sum(
        1 for i, row in enumerate(data) for j, c in enumerate(row)
        if c == "@" and _f(data, i, j) <= 4
    )


def part_two(data):
    g = _parse(data)
    t = 0
    while True:
        d = [
            (i, j) for i, r in enumerate(g) for j, c in enumerate(r)
            if c == "@" and _f(g, i, j) <= 4
        ]
        if not d:
            break
        t += len(d)
        for i, j in d:
            g[i][j] = "."
    return t
