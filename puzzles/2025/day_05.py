def _parse(data):
    r, i = map(str.splitlines, "\n".join(data).split("\n\n"))
    return [tuple(map(int, s.split("-"))) for s in r], tuple(map(int, i))


def part_one(data):
    r, i = _parse(data)
    return sum(any(x <= n <= y for x, y in r) for n in i)


def part_two(data):
    r, _ = _parse(data)
    r.sort()
    m = []
    for x, y in r:
        if not m or x > m[-1][1]:
            m.append([x, y])
        else:
            m[-1][1] = max(m[-1][1], y)
    return sum(y - x + 1 for x, y in m)
