def _parse(d):
    t, d_ = [s.split("\n") for s in "\n".join(d).split("\n\n")]
    return {x: int(y) for x, y in (s.split(": ") for s in t)}, {
        z: (op, x, y) for x, op, y, z in (s.replace(" -> ", " ").split() for s in d_)
    }


def f_(w, k, f):
    if w in k:
        return k[w]
    op, x, y = f[w]
    return {
        "OR": lambda x, y: x | y,
        "AND": lambda x, y: x & y,
        "XOR": lambda x, y: x ^ y,
    }[op](f_(x, k, f), f_(y, k, f))


def mw(char, n):
    return f"{char}{str(n).zfill(2)}"


def ck(w, n, o, f):
    if w not in f:
        return False
    op, x, y = f[w]
    return op == o and sorted([x, y]) == [mw("x", n), mw("y", n)]


def vz(w, n, f):
    if w not in f:
        return False
    op, x, y = f[w]
    return op == "XOR" and (
        n == 0
        and sorted([x, y]) == ["x00", "y00"]
        or ck(x, n, "XOR", f)
        and cb(y, n, f)
        or ck(y, n, "XOR", f)
        and cb(x, n, f)
    )


def cb(w, n, f):
    if w not in f:
        return False
    op, x, y = f[w]
    return (
        n == 1
        and op == "AND"
        and sorted([x, y]) == ["x00", "y00"]
        or op == "OR"
        and (
            ck(x, n - 1, "AND", f)
            and rc(y, n - 1, f)
            or ck(y, n - 1, "AND", f)
            and rc(x, n - 1, f)
        )
    )


def rc(w, n, f):
    if w not in f:
        return False
    op, x, y = f[w]
    return op == "AND" and (
        ck(x, n, "XOR", f) and cb(y, n, f) or ck(y, n, "XOR", f) and cb(x, n, f)
    )


def pr(f):
    return next((i for i in range(len(f)) if not vz(mw("z", i), i, f)), len(f))


def part_one(d):
    k, f = _parse(d)
    z, i = [], 0
    while True:
        k_ = "z" + str(i).rjust(2, "0")
        if k_ not in f:
            break
        z.append(f_(k_, k, f))
        i += 1
    return int("".join(map(str, z[::-1])), 2)


def part_two(data):
    _, f = _parse(data)
    sw = []
    for _ in range(4):
        bl = pr(f)
        for x in f:
            for y in f:
                if x == y:
                    continue
                f[x], f[y] = f[y], f[x]
                if pr(f) > bl:
                    break
                f[x], f[y] = f[y], f[x]
            else:
                continue
            break
        sw += [x, y]
    return ",".join(sorted(sw))
