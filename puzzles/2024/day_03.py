from re import findall


def part_one(data):
    return sum(
        int(x) * int(y)
        for x, y in findall(r"mul\((\d{1,3}),(\d{1,3})\)", "".join(data))
    )


def part_two(data):
    r, w = 0, True
    for m, x, y in findall(
        r"(mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\))", "".join(data)
    ):
        if m == "do()":
            w = True
        elif m == "don't()":
            w = False
        elif w:
            r += int(x) * int(y)
    return r
