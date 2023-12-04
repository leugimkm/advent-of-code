
def _parse(data):
    t = []
    s = 0
    for x in data:
        if x:
            s += int(x)
        else:
            t.append(s)
            s = 0
    t.append(s)
    return t


def part_one(data):
    return max(_parse(data))


def part_two(data):
    return sum(sorted(_parse(data))[-3:])


def alt_sol(filename):
    t = [
        sum(int(n) for n in lines.splitlines())
        for lines in "".join(open(filename)).split("\n\n")
    ]
    return max(t), sum(sorted(t)[-3:])
