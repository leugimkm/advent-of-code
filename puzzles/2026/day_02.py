from collections import Counter
from functools import reduce


def _parse(data):
    return data[0].strip()


def _f(s, w, p="roygbv"):
    return (p.index(w) - (s % len(p) + 1)) % len(p) + 1


def part_one(data):
    return reduce(lambda s, w: s + _f(s, w), _parse(data), 0)


def part_two(data):
    cc, s = Counter(_parse(data)), 0
    while cc:
        i, w = max((_f(s, w), w) for w in cc)
        s += i
        cc[w] -= 1
        if not cc[w]:
            del cc[w]
    return s
