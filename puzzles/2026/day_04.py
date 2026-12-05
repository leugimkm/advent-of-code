def part_one(data):
    t = 0
    for cs in data:
        for x in range(1, len(cs) + 1):
            w = True
            S = {i: set() for i in range(x)}
            for i in range(len(cs)):
                S[i % x].add(cs[i])
            for v in S.values():
                v.discard("?")
                if len(v) > 1:
                    w = False
            if w:
                t += x
                break

    return t


def part_two(data):
    t = 0
    cs = "".join(data)
    for x in range(1, len(cs) + 1):
        w = True
        S = {i: set() for i in range(x)}
        for i in range(len(cs)):
            S[i % x].add(cs[i])
        for v in S.values():
            v.discard("?")
            if len(v) > 1:
                w = False
        if w:
            t += x
            break

    return t
