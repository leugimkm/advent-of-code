def _parse(data):
    return [(r, c) for r, w in enumerate(data) for c, v in enumerate(w) if v == "#"]


def part_one(data):
    G, t = _parse(data), 0
    S = set(G)
    for x in G:
        for y in G:
            r0, c0 = x
            r1, c1 = y
            if (
                r0 < r1
                and c0 < c1
                and r1 - r0 == c1 - c0
                and (r0, c1) in S
                and (r1, c0) in S
            ):
                t += 1
    return t


def part_two(data):
    G, t = _parse(data), 0
    S = set(G)
    for x in G:
        for y in G:
            r0, c0 = x
            r1, c1 = y
            dr, dc = r1 - r0, c1 - c0
            if (
                r0 <= r1
                and c0 < c1
                and (r1 + dc, c1 - dr) in S
                and (r0 + dc, c0 - dr) in S
            ):
                t += 1
    return t
