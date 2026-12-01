from collections import deque


def _parse(data):
    return next(
        (r, c) for r, row in enumerate(data) for c, ch in enumerate(row) if ch == "S"
    )


def _f(data, sr, sc, ss):
    ans = set()
    seen = {(sr, sc)}
    q = deque([(sr, sc, ss)])
    while q:
        r, c, s = q.popleft()
        if s % 2 == 0:
            ans.add((r, c))
        if s == 0:
            continue
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if (
                nr < 0
                or nr >= len(data)
                or nc < 0
                or nc >= len(data[0])
                or data[nr][nc] == "#"
                or (nr, nc) in seen
            ):
                continue
            seen.add((nr, nc))
            q.append((nr, nc, s - 1))
    return len(ans)


def part_one(data):
    sr, sc = _parse(data)
    return _f(data, sr, sc, 64)


def part_two(data):
    sr, sc = _parse(data)
    assert len(data) == len(data[0])
    size = len(data)
    steps = 26_501_365
    assert sr == sc == size // 2
    assert steps % size == size // 2
    grid_width = steps // size - 1
    odd = (grid_width // 2 * 2 + 1) ** 2
    even = ((grid_width + 1) // 2 * 2) ** 2
    odd_points = _f(data, sr, sc, size * 2 + 1)
    even_points = _f(data, sr, sc, size * 2)
    corner_t = _f(data, size - 1, sc, size - 1)
    corner_r = _f(data, sr, 0, size - 1)
    corner_b = _f(data, 0, sc, size - 1)
    corner_l = _f(data, sr, size - 1, size - 1)
    small_tr = _f(data, size - 1, 0, size // 2 - 1)
    small_tl = _f(data, size - 1, size - 1, size // 2 - 1)
    small_br = _f(data, 0, 0, size // 2 - 1)
    small_bl = _f(data, 0, size - 1, size // 2 - 1)
    large_tr = _f(data, size - 1, 0, size * 3 // 2 - 1)
    large_tl = _f(data, size - 1, size - 1, size * 3 // 2 - 1)
    large_br = _f(data, 0, 0, size * 3 // 2 - 1)
    large_bl = _f(data, 0, size - 1, size * 3 // 2 - 1)
    return (
        odd * odd_points
        + even * even_points
        + corner_t
        + corner_r
        + corner_b
        + corner_l
        + (grid_width + 1) * (small_tr + small_tl + small_br + small_bl)
        + grid_width * (large_tr + large_tl + large_br + large_bl)
    )
