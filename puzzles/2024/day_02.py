

def _parse(data):
    return [list(map(int, line.split(" "))) for line in data]


def _f(xs):
    for i in range(len(xs) - 1):
        if not 1 <= abs(xs[i] - xs[i+1]) <= 3:
            return False
    return xs == sorted(xs) or xs == sorted(xs, reverse=True)


def part_one(data):
    return sum(_f(xs) for xs in _parse(data))


def part_two(data):
    return sum(
        _f(xs) or any(_f(xs[:i] + xs[i+1:]) for i in range(len(xs)))
        for xs in _parse(data)
    )
