def _f(d, f):
    S = {(r, c) for r, w in enumerate(d) for c, v in enumerate(w) if v == "#"}
    return sum(f(r0, c0, r1, c1, S) for r0, c0 in S for r1, c1 in S)


def part_one(data):
    return _f(
        data,
        lambda r0, c0, r1, c1, S: (
            r0 < r1
            and c0 < c1
            and r1 - r0 == c1 - c0
            and (r0, c1) in S
            and (r1, c0) in S
        ),
    )


def part_two(data):
    return _f(
        data,
        lambda r0, c0, r1, c1, S: (
            r0 <= r1
            and c0 < c1
            and (r1 + (dc := c1 - c0), c1 - (dr := r1 - r0)) in S
            and (r0 + dc, c0 - dr) in S
        ),
    )
