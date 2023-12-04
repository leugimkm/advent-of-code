

def _parse(data):
    return data[0]


def part_one(data):
    return sum(1 if c == "(" else -1 for c in _parse(data))


def part_two(data):
    k = 0
    for i, c in enumerate(_parse(data), 1):
        k = k + 1 if c == "(" else k - 1
        if k < 0:
            return i
