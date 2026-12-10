from itertools import pairwise
from operator import add, sub


def _parse(data):
    return [list(map(int, line.split())) for line in data]


def _f(arr, n, op):
    if all(x == 0 for x in arr):
        return 0
    ds = [y - x for x, y in pairwise(arr)]
    diff = _f(ds, n, op)
    return op(arr[n], diff)


def part_one(data):
    return sum(_f(ns, -1, add) for ns in _parse(data))


def part_two(data):
    return sum(_f(ns, 0, sub) for ns in _parse(data))
