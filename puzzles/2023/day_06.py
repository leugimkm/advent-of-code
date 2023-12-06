

def _parse(data):
    return [list(map(int, line.split(":")[1].split())) for line in data]


def _f(t, d):
    m = 0
    for h in range(t):
        if h * (t - h) > d:
            m += 1
    return m


def part_one(data):
    ts, ds = _parse(data)
    n = 1
    for t, d in zip(ts, ds):
        m = _f(t, d)
        n *= m
    return n


def part_two(data):
    return _f(*[int("".join(str(x) for x in d)) for d in _parse(data)])
