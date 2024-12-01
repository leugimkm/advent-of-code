

def _parse(data):
    return zip(*[tuple(map(int, line.split(" "*3))) for line in data])


def part_one(data):
    l, r = _parse(data)
    return sum(abs(x - y) for x, y in zip(sorted(l), sorted(r)))


def part_two(data):
    l, r = _parse(data)
    return sum(x * r.count(x) for x in l)
