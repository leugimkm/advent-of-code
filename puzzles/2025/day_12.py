def _parse(data):
    a, b = data.split("\n\n")[:-1], data.split("\n\n")[-1].splitlines()
    s = {
        int(x.splitlines()[0][:-1]): sum(
            c == "#" for r in x.splitlines()[1:] for c in r
        )
        for x in a
    }
    r = [
        (
            int(r.split(": ")[0].split("x")[0]),
            int(r.split(": ")[0].split("x")[1]),
            list(map(int, r.split(": ")[1].split())),
        )
        for r in b
    ]
    return s, r


def part_one(data):
    s, r = _parse("\n".join(data))
    return sum(
        sum(n * s[i] for i, n in enumerate(ns)) * 1.3 < R * C and 1 or 0
        for R, C, ns in r
    )


def part_two(data):
    return None
