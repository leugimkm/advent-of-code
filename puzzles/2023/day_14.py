

def _f(d, f):
    return f(
        "#".join([
            "".join(sorted(f(g), reverse=True)) for g in r.split("#")
        ]) for r in f(map("".join, zip(*d)))
    )


def _parse(data):
    return list(map("".join, zip(*_f(data, list))))


def _g(d):
    return sum(r.count("O") * (len(d) - i) for i, r in enumerate(d))


def part_one(data):
    return _g(_parse(data))


def part_two(data):
    grid = tuple(data)
    seen, arr, i = {grid}, [grid], 0
    while True:
        i += 1
        for _  in range(4):
            grid = tuple(r[::-1] for r in _f(grid, tuple))
        if grid in seen:
            break
        seen.add(grid)
        arr.append(grid)
    first = arr.index(grid)
    return _g(arr[(1_000_000_000 - first) % (i - first) + first])
