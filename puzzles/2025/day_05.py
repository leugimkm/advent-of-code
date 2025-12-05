def _parse(data):
    r, i = map(str.splitlines, "\n".join(data).split("\n\n"))
    return [tuple(map(int, s.split("-"))) for s in r], tuple(map(int, i))


def part_one(data):
    r, i = _parse(data)
    return sum(any(x <= n <= y for x, y in r) for n in i)


def part_two(data):
    r, _ = _parse(data)
    r.sort()
    t, (a, b) = 0, r[0]
    for x, y in r[1:]:
        if x > b:
            t, a, b = t + b - a + 1, x, y
        else:
            b = max(b, y)
    return t + b - a + 1
