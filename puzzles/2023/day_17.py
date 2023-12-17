from heapq import heappush, heappop

T = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def _parse(data):
    return [list(map(int, line.strip())) for line in data]


def part_one(data):
    grid, seen = _parse(data), set()
    pq = [(0, 0, 0, 0, 0, 0)]
    while pq:
        h1, r, c, dr, dc, n = heappop(pq)
        if r == len(grid) - 1 and c == len(grid[0]) - 1:
            return h1
        if (r, c, dr, dc, n) in seen:
            continue
        seen.add((r, c, dr, dc, n))
        if n < 3 and (dr, dc) != (0, 0):
            nr = r + dr
            nc = c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                heappush(pq, (h1 + grid[nr][nc], nr, nc, dr, dc, n + 1))
        for ndr, ndc in T:
            if (ndr, ndc) != (dr, dc) and (ndr, ndc) != (-dr, -dc):
                nr = r + ndr
                nc = c + ndc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                    heappush(pq, (h1 + grid[nr][nc], nr, nc, ndr, ndc, 1))
    return None


def part_two(data):
    grid, seen = _parse(data), set()
    pq = [(0, 0, 0, 0, 0, 0)]
    while pq:
        h1, r, c, dr, dc, n = heappop(pq)
        if r == len(grid) - 1 and c == len(grid[0]) - 1 and n >= 4:
            return h1
        if (r, c, dr, dc, n) in seen:
            continue
        seen.add((r, c, dr, dc, n))
        if n < 10 and (dr, dc) != (0, 0):
            nr = r + dr
            nc = c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                heappush(pq, (h1 + grid[nr][nc], nr, nc, dr, dc, n + 1))
        if n >= 4 or (dr, dc) == (0, 0):
            for ndr, ndc in T:
                if (ndr, ndc) != (dr, dc) and (ndr, ndc) != (-dr, -dc):
                    nr = r + ndr
                    nc = c + ndc
                    if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                        heappush(pq, (h1 + grid[nr][nc], nr, nc, ndr, ndc, 1))
    return None
