from collections import deque


def bfs(g, n, ss="#"):
    q, s = deque([(0, 0, 0)]), set()
    while q:
        d, r, c = q.popleft()
        if (r, c) == (n - 1, n - 1):
            return d
        if (r, c) in s:
            continue
        s.add((r, c))
        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            rr, cc = r + dr, c + dc
            if 0 <= rr < n and 0 <= cc < n and g[rr][cc] != ss:
                q.append((d + 1, rr, cc))


def f(d, w=True, n=71):
    g = [["." for _ in range(n)] for _ in range(n)]
    for i, (x, y) in enumerate([tuple(map(int, s.split(","))) for s in d]):
        if 0 <= y < n and 0 <= x < n:
            g[x][y] = "#"
        if w and i == 1023:
            return bfs(g, n)
        elif not w and not bfs(g, n):
            return f"{x},{y}"


def part_one(data):
    return f(data)


def part_two(data):
    return f(data, False)
