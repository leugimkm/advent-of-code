from functools import cache, reduce
from operator import mul


def _parse(data):
    return {a: b.split() for a, b in (s.split(": ") for s in data)}


def _f(g):
    @cache
    def _g(s, d):
        return int(s == d) or sum(_g(x, d) for x in g.get(s, []))

    return _g


def part_one(data):
    return _f(_parse(data))("you", "out")


def part_two(data):
    return sum(
        reduce(mul, (_f(_parse(data))(a, b) for a, b in s))
        for s in (
            (("svr", "dac"), ("dac", "fft"), ("fft", "out")),
            (("svr", "fft"), ("fft", "dac"), ("dac", "out")),
        )
    )
