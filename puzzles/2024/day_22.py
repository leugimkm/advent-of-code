from collections import defaultdict


def f(n):
    for x in (64, 1 / 32, 2048):
        n = (n ^ int(n * x)) % 16777216
    return n


def part_one(d, t=0):
    for n in map(int, d):
        for _ in range(2000):
            n = f(n)
        t += n
    return t


def part_two(d):
    t = defaultdict(int)
    for n in map(int, d):
        m = [n % 10]
        for _ in range(2000):
            n = f(n)
            m.append(n % 10)
        s = set()
        for i in range(len(m) - 4):
            a, b, c, d_, e = m[i : i + 5]
            z = (b - a, c - b, d_ - c, e - d_)
            if z in s:
                continue
            s.add(z)
            t[z] += e
    return max(t.values())
