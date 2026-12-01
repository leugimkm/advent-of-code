def part_one(data):
    m, k = data, 0
    for r in range(len(m)):
        for c in range(len(m[0])):
            if m[r][c] != "X":
                continue
            for dr, dc in (
                (-1, 0),
                (-1, 1),
                (0, 1),
                (1, 1),
                (1, 0),
                (1, -1),
                (0, -1),
                (-1, -1),
            ):
                if dr == dc == 0:
                    continue
                if not (0 <= r + 3 * dr < len(m) and 0 <= c + 3 * dc < len(m[0])):
                    continue
                if (
                    m[r + dr][c + dc] == "M"
                    and m[r + 2 * dr][c + 2 * dc] == "A"
                    and m[r + 3 * dr][c + 3 * dc] == "S"
                ):
                    k += 1
    return k


def part_two(data):
    m, k = data, 0
    for r in range(1, len(m) - 1):
        for c in range(1, len(m[0]) - 1):
            if m[r][c] != "A":
                continue
            if "".join(
                (
                    m[r - 1][c - 1],
                    m[r - 1][c + 1],
                    m[r + 1][c + 1],
                    m[r + 1][c - 1],
                )
            ) in ("MMSS", "MSSM", "SSMM", "SMMS"):
                k += 1
    return k
