def part_one(data):
    d, t = [], 0
    for i, c in enumerate(data[0]):
        x = int(c)
        if i % 2 == 0:
            d += [t] * x
            t += 1
        else:
            d += [-1] * x
    for i in [i for i, x in enumerate(d) if x == -1]:
        while d[-1] == -1:
            d.pop()
        if len(d) <= i:
            break
        d[i] = d.pop()
    return sum(i * x for i, x in enumerate(d))


def part_two(data):
    f, b, i_, p = {}, [], 0, 0
    for i, c in enumerate(data[0]):
        x = int(c)
        if i % 2 == 0:
            f[i_] = (p, x)
            i_ += 1
        elif x != 0:
            b.append((p, x))
        p += x
    while i_ > 0:
        i_ -= 1
        ps, sz = f[i_]
        for i, (s, l) in enumerate(b):
            if s > ps:
                b = b[:i]
                break
            if sz <= l:
                f[i_] = (s, sz)
                if sz == l:
                    b.pop(i)
                else:
                    b[i] = (s + sz, l - sz)
                break
    return sum(_i * x for _i, (_p, _s) in f.items() for x in range(_p, _p + _s))
