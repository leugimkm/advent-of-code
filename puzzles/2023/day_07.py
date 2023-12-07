
R1 = {"T": "A", "J": "B", "Q": "C", "K": "D", "A": "E"}
R2 = {"T": "A", "J": ".", "Q": "C", "K": "D", "A": "E"}


def _parse(data):
    return [(x, int(y)) for line in data for x, y in [line.split()]]


def _score(d):
    k = [d.count(c) for c in d]
    if 5 in k:
        return 6
    if 4 in k:
        return 5
    if 3 in k:
        if 2 in k:
            return 4
        return 3
    if k.count(2) == 4:
        return 2
    if 2 in k:
        return 1
    return 0


def _strength(d, dd, f):
    return (f(d), [dd.get(c, c) for c in d])


def _replace(d):
    if d == "":
        return [""]
    return [
        x + y
        for x in ("23456789TQKA" if d[0] == "J" else d[0])
        for y in _replace(d[1:])
    ]


def _classify(d):
    return max(map(_score, _replace(d)))


def _f(d, dd, f):
    data = _parse(d)
    data.sort(key=lambda x: _strength(x[0], dd, f))
    return data


def _total(d):
    return sum(r * b for r, (_, b) in enumerate(d, 1))


def part_one(data):
    return _total(_f(data, R1, _score))


def part_two(data):
    return _total(_f(data, R2, _classify))
