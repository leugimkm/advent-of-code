import re


def _parse(data):
    return "".join(data)


def part_one(data):
    return sum(
        int(x) * int(y) for x, y in
        re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", _parse(data))
    )


def part_two(data):
    ms = re.findall(
        r"(mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\))", _parse(data)
    )
    r, w = 0, True
    for m, x, y in ms:
        if m == "do()":
            w = True
        elif m == "don't()":
            w = False
        elif w:
            r += int(x) * int(y)
    return r
