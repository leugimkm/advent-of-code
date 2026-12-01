from re import findall


def f(d, w=11, h=7, k=100):
    r = [
        ((px + vx * k) % w, (py + vy * k) % h)
        for px, py, vx, vy in [tuple(map(int, findall(r"-?\d+", s))) for s in d]
    ]
    q = [0] * 4
    mw = (w - 1) // 2
    mh = (h - 1) // 2
    for px, py in r:
        if px != mw and py != mh:
            q[(px > mw) * 2 + (py > mh)] += 1
    return q[0] * q[1] * q[2] * q[3]


def part_one(data, w=101, h=103):
    return f(data, w, h)


def part_two(data, w=101, h=103):
    return min((f(data, w, h, s), s) for s in range(w * h))[1]


def g(d):
    for i in range(1, int(1e5)):
        s = set()
        for x, y, vx, vy in [tuple(map(int, findall(r"-?\d+", s))) for s in d]:
            s.add(((x + i * vx) % 101, (y + i * vy) % 103))
        if len(s) == len(d):
            break
    print(
        "\n".join(
            "".join(" " if (x, y) not in s else "#" for x in range(103))
            for y in range(101)
        )
    )
