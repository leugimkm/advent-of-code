def _parse(data):
    return list(map(int, data))


def part_one(data):
    d = _parse(data)
    n, t = len(d), 0
    for i in range(n):
        for j in range(i + 1, n):
            if i != j and (d[i] + d[j]) == 2020:
                t = d[i] * d[j]
                break
    return t


def part_two(data):
    d = _parse(data)
    n, t = len(d), 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if i != j and (d[i] + d[j] + d[k]) == 2020:
                    t = d[i] * d[j] * d[k]
                    break
    return t
