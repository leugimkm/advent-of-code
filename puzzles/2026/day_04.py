def _f(cs):
    for x in range(1, len(cs) + 1):
        S = {i: set() for i in range(x)}
        for i, c in enumerate(cs):
            S[i % x].add(c)
        if all(len(v - {"?"}) <= 1 for v in S.values()):
            return x
    return 0


def part_one(data):
    return sum(_f(cs) for cs in data)


def part_two(data):
    return _f("".join(data))
