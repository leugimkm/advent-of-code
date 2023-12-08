from math import gcd


def _parse(data):
    d = {}
    for line in data[2:]:
        pos, t = line.split(" = ")
        d[pos] = t[1:-1].split(", ")
    return data[0], d


def part_one(data):
    s, d = _parse(data)
    c = "AAA"
    i = 0
    while c != "ZZZ":
        i += 1
        c = d[c][0 if s[0] == "L" else 1]
        s = s[1:] + s[0]
    return i


def part_two(data):
    ss, d = _parse(data)
    ps = [k for k in d if k.endswith("A")]
    cc = []
    for c in ps:
        t = []
        s = ss
        i = 0
        first_z = None
        while True:
            while i == 0 or not c.endswith("Z"):
                i += 1
                c = d[c][0 if s[0] == "L" else 1]
                s = s[1:] + s[0]
            t.append(i)
            if first_z is None:
                first_z = c
                i = 0
            elif c == first_z:
                break
        cc.append(t)
    ns = [c[0] for c in cc]
    lcm = ns.pop()
    for n in ns:
        lcm = lcm * n // gcd(lcm, n)
    return lcm
