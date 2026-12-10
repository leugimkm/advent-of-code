T = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def _f(data):
    ps = [(0, 0)]
    b = 0
    for line in data:
        d, n, _ = line.split()
        dr, dc = T[d]
        n = int(n)
        b += n
        r, c = ps[-1]
        ps.append((r + dr * n, c + dc * n))
    return ps, b


def _g(data):
    ps = [(0, 0)]
    b = 0
    for line in data:
        _, _, x = line.split()
        x = x[2:-1]
        dr, dc = T["RDLU"[int(x[-1])]]
        n = int(x[:-1], 16)
        b += n
        r, c = ps[-1]
        ps.append((r + dr * n, c + dc * n))
    return ps, b


def _h(p, b):
    A = (
        abs(
            sum(p[i][0] * (p[i - 1][1] - p[(i + 1) % len(p)][1]) for i in range(len(p)))
        )
        // 2
    )
    return (A - b // 2 + 1) + b


def part_one(data):
    return _h(*_f(data))


def part_two(data):
    return _h(*_g(data))
