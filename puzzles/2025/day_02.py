def _parse(data):
    return [tuple(map(int, s.split("-"))) for s in "".join(data).split(",")]


def _f(n):
    s = str(n)
    return len(s) % 2 == 0 and s[: len(s) // 2] == s[len(s) // 2 :]


def _g(n):
    s = str(n)
    return any(
        len(s) % k == 0 and s == s[: len(s) // k] * k
        for k in range(2, len(s) + 1)
    )


def part_one(data):
    return sum(n for x, y in _parse(data) for n in range(x, y + 1) if _f(n))


def part_two(data):
    return sum(n for x, y in _parse(data) for n in range(x, y + 1) if _g(n))
