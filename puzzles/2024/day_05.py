from functools import cmp_to_key


def _parse(data):
    t, d, w = [], {}, True
    for line in data:
        if not line:
            w = False
            continue
        if w:
            x, y = map(int, line.split("|"))
            d.update({(x, y): -1, (y, x): 1})
        else:
            t.append(list(map(int, line.split(","))))
    return d, t


def _f(v, d):
    return not any(
        d.get((v[i], v[j]), 0) == 1
        for i in range(len(v)) for j in range(i + 1, len(v))
    )


def part_one(data):
    d, ss = _parse(data)
    return sum(s[len(s) // 2] for s in ss if _f(s, d))


def part_two(data):
    d, ss = _parse(data)
    return sum(
        sorted(s, key=cmp_to_key(lambda x, y: d.get((x, y), 0)))[len(s) // 2]
        for s in ss if not _f(s, d)
    )
