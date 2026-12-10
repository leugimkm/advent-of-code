def _f(x, y):
    return len([v for v in x if v in y])


def _parse(data):
    t = []
    for line in data:
        s = line.split(":")[1].strip()
        x, y = [list(map(int, i.split())) for i in s.split(" | ")]
        t.append([x, y])
    return t


def part_one(data):
    d = {k: 2 ** (k - 1) for k in range(1, 11)}
    t = [_f(x, y) for x, y in _parse(data)]
    return sum(d[x] for x in t if x != 0)


def part_two(data):
    d = {}
    for i, (x, y) in enumerate(_parse(data)):
        if i not in d:
            d[i] = 1
        for n in range(i + 1, i + _f(x, y) + 1):
            d[n] = d.get(n, 1) + d[i]
    return sum(d.values())
