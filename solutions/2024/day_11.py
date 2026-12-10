from functools import cache


def part_one(data):
    ss = list(map(int, data[0].split()))
    for _ in range(25):
        t = []
        for s in ss:
            if s == 0:
                t.append(1)
            elif len(str(s)) % 2 == 0:
                t.append(int(str(s)[: len(str(s)) // 2]))
                t.append(int(str(s)[len(str(s)) // 2 :]))
            else:
                t.append(s * 2024)
        ss = t
    return len(ss)


@cache
def f(s, k):
    if k == 0:
        return 1
    if s == 0:
        return f(1, k - 1)
    if len(str(s)) % 2 == 0:
        return f(int(str(s)[: len(str(s)) // 2]), k - 1) + f(
            int(str(s)[len(str(s)) // 2 :]), k - 1
        )
    return f(s * 2024, k - 1)


def part_two(data):
    return sum(f(s, 75) for s in list(map(int, data[0].split())))
