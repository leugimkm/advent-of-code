cache = {}


def _parse(data):
    return zip(
        *[
            (s, tuple(map(int, n.split(","))))
            for line in data
            for s, n in [line.split()]
        ]
    )


def _f(ss, ns):
    if ss == "":
        return 1 if ns == () else 0
    if ns == ():
        return 0 if "#" in ss else 1
    r = 0
    if ss[0] in ".?":
        r += _f(ss[1:], ns)
    if (
        ss[0] in "#?"
        and ns[0] <= len(ss)
        and "." not in ss[: ns[0]]
        and (ns[0] == len(ss) or ss[ns[0]] != "#")
    ):
        r += _f(ss[ns[0] + 1 :], ns[1:])
    return r


def _g(ss, ns):
    if ss == "":
        return 1 if ns == () else 0
    if ns == ():
        return 0 if "#" in ss else 1
    k = (ss, ns)
    if k in cache:
        return cache[k]
    r = 0
    if ss[0] in ".?":
        r += _g(ss[1:], ns)
    if (
        ss[0] in "#?"
        and ns[0] <= len(ss)
        and "." not in ss[: ns[0]]
        and (ns[0] == len(ss) or ss[ns[0]] != "#")
    ):
        r += _g(ss[ns[0] + 1 :], ns[1:])
    cache[k] = r
    return r


def part_one(data):
    return sum(_f(s, n) for s, n in zip(*_parse(data)))


def part_two(data):
    return sum(_g("?".join([s] * 5), n * 5) for s, n in zip(*_parse(data)))
