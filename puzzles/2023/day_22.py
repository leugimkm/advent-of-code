from collections import deque


def _parse(data):
    t = [list(map(int, line.replace("~", ",").split(","))) for line in data]
    t.sort(key=lambda x: x[2])
    return t


def _f(a, b):
    return (
        max(a[0], b[0]) <= min(a[3], b[3]) and
        max(a[1], b[1]) <= min(a[4], b[4])
    )


def _g(bs):
    for i, b in enumerate(bs):
        max_z = 1
        for c in bs[:i]:
            if _f(b, c):
                max_z = max(max_z, c[5] + 1)
        b[5] -= b[2] - max_z
        b[2] = max_z
    bs.sort(key=lambda x: x[2])
    k_v = {i: set() for i in range(len(bs))}
    v_k = {i: set() for i in range(len(bs))}
    for j, u in enumerate(bs):
        for i, l in enumerate(bs[:j]):
            if _f(l, u) and u[2] == l[5] + 1:
                k_v[i].add(j)
                v_k[j].add(i)
    return bs, k_v, v_k


def part_one(data):
    bs = _parse(data)
    bs, k_v, v_k = _g(bs)
    t = 0
    for i in range(len(bs)):
        if all(len(v_k[j]) >= 2 for j in k_v[i]):
            t += 1
    return t


def part_two(data):
    bs = _parse(data)
    bs, k_v, v_k = _g(bs)
    t = 0
    for i in range(len(bs)):
        q = deque(j for j in k_v[i] if len(v_k[j]) == 1)
        falling = set(q)
        falling.add(1)
        while q:
            j = q.popleft()
            for k in k_v[j] - falling:
                if v_k[k] <= falling:
                    q.append(k)
                    falling.add(k)
        t += len(falling) - 1
    return t
