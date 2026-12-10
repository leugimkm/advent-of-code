def _f(g, i, j):
    return sum(
        g[y][x] == "@"
        for y in range(max(0, i - 1), min(len(g), i + 2))
        for x in range(max(0, j - 1), min(len(g[0]), j + 2))
    )


def part_one(data):
    return sum(
        c == "@" and _f(data, i, j) <= 4
        for i, r in enumerate(data)
        for j, c in enumerate(r)
    )


def part_two(data):
    g, t = [list(s) for s in data], 0
    while True:
        d = [
            (i, j)
            for i, r in enumerate(g)
            for j, c in enumerate(r)
            if c == "@" and _f(g, i, j) <= 4
        ]
        if not d:
            break
        t += len(d)
        for i, j in d:
            g[i][j] = "."
    return t
