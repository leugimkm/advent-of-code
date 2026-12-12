def _parse(data):
    R = []
    for l in data:
        x, _, y, *c = l.split()[2:]
        R.append((x, y, c[2] if c else None, int(c[3]) if c else 0))
    return R


def _f(data, v=2026):
    a = v
    for x, y, op, z in _parse(data):
        if op == "<" and not (a < z):
            continue
        if op == ">" and not (a > z):
            continue
        a = a + int(y) if x == "acc" else int(x) - a
    return a


def _g(data, v=2026):
    I = [v, v + 1]
    for x, y, op, z in reversed(_parse(data)):
        P = (
            [b - int(y) for b in I]
            if x == "acc"
            else [int(x) - b + 1 for b in reversed(I)]
        )
        if not op:
            I = P
            continue
        k = z + (op == ">")
        L, R = (I, P) if op == ">" else (P, I)
        L = [b for b in L if b < k]
        R = [b for b in R if b > k]
        I = L + ([k] if (len(L) + len(R)) % 2 else []) + R
    return sum(I[1::2]) - sum(I[::2])


def part_one(data):
    return _f(data)


def part_two(data):
    return _g(data)
