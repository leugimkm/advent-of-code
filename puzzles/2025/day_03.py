def _parse(data):
    return [list(map(int, s)) for s in data]


def part_one(data):
    return sum(
        (t := max(b[:-1])) * 10 + max(b[b.index(t) + 1 :])
        for b in _parse(data)
    )


def part_two(data):
    t, k = 0, 12
    for b in _parse(data):
        s, r = 0, []
        for i in range(k):
            e = len(b) - (k - i)
            x = max(b[s : e + 1])
            s = b.index(x, s) + 1
            r.append(str(x))
        t += int("".join(r))
    return t
