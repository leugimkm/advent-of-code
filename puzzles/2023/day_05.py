

def _parse(data):
    ss = list(map(int, data[0][7:].split()))
    t, rs = [], []
    for line in data[2:]:
        if not line == "" and not line[0] in "sfwlth":
            rs.append(list(map(int, line.split())))
        if line == "":
            t.append(rs)
            rs = []
    t.append(rs)
    return ss, t


def part_one(data):
    ss, data = _parse(data)
    for line in data:
        t = []
        for n in ss:
            for d, s, r in line:
                if s <= n < s + r:
                    t.append(n - s + d)
                    break
            else:
                t.append(n)
        ss = t
    return min(ss)


def part_two(data):
    xs, data = _parse(data)
    ss = [
        (xs[i], xs[i] + xs[i + 1])
        for i in range(0, len(xs), 2)
    ]
    for line in data:
        t = []
        while len(ss) > 0:
            s, e = ss.pop()
            for a, b, c in line:
                os, oe = max(s, b), min(e, b + c)
                if os < oe:
                    t.append((os - b + a, oe - b + a))
                    if os > s:
                        ss.append((s, os))
                    if e > oe:
                        ss.append((oe, e))
                    break
            else:
                t.append((s, e))
        ss = t
    return min(ss)[0]
