

def _parse(data):
    r = []
    for line in data:
        t = []
        for g in line.split(": ")[1].split("; "):
            d = {}
            for s in g.split(", "):
                v, k = s.split(" ")
                d[k] = int(v)
            t.append(d)
        r.append(t)
    return r


def part_one(data):
    d = {"red": 12, "green": 13, "blue": 14}
    neg = []
    data = _parse(data)
    for i, gs in enumerate(data, 1):
        for g in gs:
            for k in g.keys():
                if g[k] > d[k]:
                    neg.append(i)
    return (i*(i + 1) // 2) - sum(set(neg))


def part_two(data):
    r = []
    data = _parse(data)
    for gs in data:
        p = 1
        m = {"red": 0, "green": 0, "blue": 0}
        for g in gs:
            for k in g.keys():
                if g[k] > m[k]:
                    m[k] = g[k]
        for x in m.values():
            p *= x
        r.append(p)
    return sum(r)
