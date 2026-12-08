from math import isqrt


def _parse(data):
    s, p, l = data
    return (
        s.removeprefix("Seed: "),
        int(p.removeprefix("Password start: ")) - 1,
        int(l.removeprefix("Password length: ")),
    )


def _c(S, i):
    L = len(S)
    while i >= L:
        n = isqrt(2 * (d := i - L))
        while n * (n + 1) // 2 <= d:
            n += 1
        i = 2 * n - 2 - (i - L - (n - 1) * n // 2)
    return S[i]


def _f(data, o=0):
    S, p, l = _parse(data)
    return "".join(_c(S, p + o + i) for i in range(l))


def part_one(data):
    return _f(data)


def part_two(data):
    return _f(data, 100_000_000_000_000)
