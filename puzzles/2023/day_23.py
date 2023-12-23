

def _parse(data):
    start = (0, data[0].index("."))
    end = (len(data) - 1, data[-1].index("."))
    points = [start, end]
    for r, row in enumerate(data):
        for c, ch in enumerate(row):
            if ch == "#":
                continue
            neighbors = 0
            for nr, nc in [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]:
                if (
                    0 <= nr < len(data) and 0 <= len(data[0]) and
                    data[nr][nc] != "#"
                ):
                    neighbors += 1
            if neighbors >= 3:
                points.append((r, c))
    return (start, end), points, {pt: {} for pt in points}


def dfs(pt, end, seen, graph):
    if pt == end:
        return 0
    m = -float("inf")
    seen.add(pt)
    for nx in graph[pt]:
        if nx not in seen:
            m = max(m, dfs(nx, end, seen, graph) + graph[pt][nx])
    seen.remove(pt)
    return m


def _f(data, points, graph, condition):
    for sr, sc in points:
        stack = [(0, sr, sc)]
        seen = {(sr, sc)}
        while stack:
            n, r, c = stack.pop()
            if n != 0 and (r, c) in points:
                graph[(sr, sc)][(r, c)] = n
                continue
            for dr, dc in condition(r, c):
                nr = r + dr
                nc = c + dc
                if (
                    0 <= nr < len(data) and 0 <= nc < len(data[0]) and
                    data[nr][nc] != "#" and (nr, nc) not in seen
                ):
                    stack.append((n+1, nr, nc))
                    seen.add((nr, nc))
    seen = set()
    return graph


def part_one(data):
    (start, end), points, graph = _parse(data)
    dirs = {
        "^": [(-1, 0)],
        "v": [(1, 0)],
        "<": [(0, -1)],
        ">": [(0, 1)],
        ".": [(-1, 0), (1, 0), (0, -1), (0, 1)],
    }
    condition = lambda x, y: dirs[data[x][y]]
    return dfs(start, end, set(), _f(data, points, graph, condition))


def part_two(data):
    (start, end), points, graph = _parse(data)
    condition = lambda x, y: [(-1, 0), (1, 0), (0, -1), (0, 1)]
    return dfs(start, end, set(), _f(data, points, graph, condition))

