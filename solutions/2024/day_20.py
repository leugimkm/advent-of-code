def f(g, w):
    return [(r, c) for r in range(len(g)) for c in range(len(g[0])) if w(g[r][c])]


def h(g, r, c, x="E", y="#"):
    ds = [[-1] * len(g[0]) for _ in range(len(g))]
    ds[r][c] = 0
    while g[r][c] != x:
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if nr < 0 or nc < 0 or nr >= len(g) or nc >= len(g[0]):
                continue
            if g[nr][nc] == y or ds[nr][nc] != -1:
                continue
            ds[nr][nc] = ds[r][c] + 1
            r, c = nr, nc
    return ds


def part_one(data, z=102, y=lambda x: x == "S"):
    g = [list(s) for s in data]
    r, c = f(g, y)[0]
    ds, t = h(g, r, c), 0
    for r, c in f(g, lambda x: x != "#"):
        for nr, nc in [(r + 2, c), (r + 1, c + 1), (r, c + 2), (r - 1, c + 1)]:
            if nr < 0 or nc < 0 or nr >= len(g) or nc >= len(g):
                continue
            if g[nr][nc] == "#":
                continue
            if abs(ds[r][c] - ds[nr][nc]) >= z:
                t += 1
    return t


def part_two(data, z=100, y=lambda x: x == "S"):
    g = [list(s) for s in data]
    r, c = f(g, y)[0]
    ds, t = h(g, r, c), 0
    for r, c in f(g, lambda x: x != "#"):
        for rs in range(2, 21):
            for dr in range(rs + 1):
                for nr, nc in {
                    (r + dr, c + rs - dr),
                    (r + dr, c - rs + dr),
                    (r - dr, c + rs - dr),
                    (r - dr, c - rs + dr),
                }:
                    if (
                        0 <= nr < len(g)
                        and 0 <= nc < len(g[0])
                        and g[nr][nc] != "#"
                        and ds[r][c] - ds[nr][nc] >= z + rs
                    ):
                        t += 1
    return t
