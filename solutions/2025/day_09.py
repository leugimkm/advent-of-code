def _parse(data):
    return [tuple(map(int, s.split(","))) for s in data]


def _f(p):
    v, h = [], []
    for i, (x1, y1) in enumerate(p):
        x2, y2 = p[(i + 1) % len(p)]
        if x1 == x2:
            _y, y_ = sorted((y1, y2))
            if _y != y_:
                v.append((x1, _y, y_))
        elif y1 == y2:
            _x, x_ = sorted((x1, x2))
            if _x != x_:
                h.append((y1, _x, x_))
    return v, h


def _g(x, y, v):
    return sum(_y <= y < y_ and _x_ >= x for _x_, _y, y_ in v) % 2 == 1


def _h(_x, x_, _y, y_, v, h):
    return any(
        _x < x < x_ and not (y__ <= _y or __y >= y_) for x, __y, y__ in v
    ) or any(_y < y < y_ and not (x__ <= _x or __x >= x_) for y, __x, x__ in h)


def part_one(data):
    p, t = _parse(data), 0
    for i, (x1, y1) in enumerate(p):
        for x2, y2 in p[i + 1 :]:
            t = max(t, (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1))
    return t


def part_two(data):
    p, t = _parse(data), 0
    v, h = _f(p)
    for i, (x1, y1) in enumerate(p):
        for x2, y2 in p[i + 1 :]:
            (_x, x_), (_y, y_) = sorted((x1, x2)), sorted((y1, y2))
            cx, cy = (_x + x_) / 2.0, (_y + y_) / 2.0
            if _g(cx, cy, v) and not _h(_x, x_, _y, y_, v, h):
                t = max(t, (x_ - _x + 1) * (y_ - _y + 1))
    return t
