def _parse(data):
    return [[s for s in line if s.isdigit()] for line in data]


def part_one(data):
    return sum(int(line[0] + line[-1]) for line in _parse(data))


def part_two(data):
    ns = "one two three four five six seven eight nine"
    r = 0
    for line in data:
        d = []
        for i, s in enumerate(line):
            if s.isdigit():
                d.append(s)
            for j, v in enumerate(ns.split()):
                if line[i:].startswith(v):
                    d.append(str(j + 1))
        r += int(d[0] + d[-1])
    return r
