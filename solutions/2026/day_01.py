from collections import Counter
from math import prod


def _parse(data):
    return Counter(int(x) for x in data).most_common()


def part_one(data):
    return prod([x for x, _ in _parse(data)[:3]])


def part_two(data):
    return prod([x for x, _ in _parse(data)[-3:]])
