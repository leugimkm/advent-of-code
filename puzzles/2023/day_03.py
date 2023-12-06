

def _f(x, y, d):
    return (
        x < 0 or x >= len(d) or
        y < 0 or y >= len(d[x]) or
        not d[x][y].isdigit()
    )


def _g(a, b, d, ss):
    for x in a:
        for y in b:
            if _f(x, y, d):
                continue
            while y > 0 and d[x][y - 1].isdigit():
                y -= 1
            ss.add((x, y))
    return


def _h(ss, d):
    t = []
    for i, j in ss:
        s = ""
        while j < len(d[i]) and d[i][j].isdigit():
            s += d[i][j]
            j += 1
        t.append(int(s))
    return t


def part_one(data):
    ss = set()
    for i, row in enumerate(data):
        for j, ch in enumerate(row):
            if ch.isdigit() or ch == ".":
                continue
            _g(range(i - 1, i + 2), range(j -1, j + 2), data, ss)
    return sum(_h(ss, data))


def part_two(data):
    t = 0
    for i, row in enumerate(data):
        for j, ch in enumerate(row):
            if ch != "*":
                continue
            ss = set()
            _g([i - 1, i, i + 1], [j - 1, j, j + 1], data, ss)
            if len(ss) != 2:
                continue
            ns = _h(ss, data)
            t += ns[0] * ns[1]
    return t
