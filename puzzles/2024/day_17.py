from re import findall


def part_one(data):
    a, b, c, *p = map(int, findall(r"\d+", "".join(data)))
    pt, ot = 0, []
    f = lambda op: [op, op, op, op, a, b, c][op]
    while pt < len(p):
        i, op = p[pt], p[pt + 1]
        if i == 0:
            a >>= f(op)
        elif i == 1:
            b ^= op
        elif i == 2:
            b = f(op) % 8
        elif i == 3 and a != 0:
            pt = op - 2
        elif i == 4:
            b ^= c
        elif i == 5:
            ot.append(f(op) % 8)
        elif i == 6:
            b = a >> f(op)
        elif i == 7:
            c = a >> f(op)
        pt += 2
    return ",".join(map(str, ot))


def part_two(data):
    p = list(map(int, findall(r"\d+", "".join(data))[3:]))

    def f(tg, ans):
        if not tg:
            return ans
        for t in range(8):
            a, b, c, ot = (ans << 3 | t), 0, 0, None
            g = lambda op: [op, op, op, op, a, b, c][op]
            for pt in range(0, len(p) - 2, 2):
                i, op = p[pt], p[pt + 1]
                if i == 1:
                    b ^= op
                elif i == 2:
                    b = g(op) % 8
                elif i == 4:
                    b ^= c
                elif i == 5:
                    ot = g(op) % 8
                elif i == 6:
                    b = a >> g(op)
                elif i == 7:
                    c = a >> g(op)
                if ot == tg[-1]:
                    sb = f(tg[:-1], a)
                    if sb is not None:
                        return sb

    return f(p, 0)
