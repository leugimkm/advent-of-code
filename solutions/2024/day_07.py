def _parse(data):
    return [
        [int(t), [int(x) for x in ns.strip().split()]]
        for t, ns in (s.strip().split(":") for s in data)
    ]


def _f(t, a, w):
    if len(a) == 1:
        return t == a[0]
    if t % a[-1] == 0 and _f(t // a[-1], a[:-1], w):
        return True
    if t > a[-1] and _f(t - a[-1], a[:-1], w):
        return True
    return (
        w
        and str(t).endswith(str(a[-1]))
        and len(str(t)) > len(str(a[-1]))
        and _f(int(str(t)[: -len(str(a[-1]))]), a[:-1], w)
    )


def part_one(data):
    return sum(t for t, a in _parse(data) if _f(t, a, False))


def part_two(data):
    return sum(t for t, a in _parse(data) if _f(t, a, True))
