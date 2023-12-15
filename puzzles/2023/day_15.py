

def _parse(data):
    return data[0].split(",")


def _f(ss):
    v = 0
    for s in ss:
        v += ord(s)
        v *= 17
        v %= 256
    return v


def part_one(data):
    data = _parse(data)
    return sum(map(_f, data))


def part_two(data):
    data = _parse(data)
    boxes = [[] for _ in range(256)]
    focal = {}
    for s in data:
        if "-" in s:
            l = s[:-1]
            idx = _f(l)
            if l in boxes[idx]:
                boxes[idx].remove(l)
        else:
            l, len_ = s.split("=")
            len_ = int(len_)
            idx = _f(l)
            if l not in boxes[idx]:
                boxes[idx].append(l)
            focal[l] = len_
    total = 0
    for bn, b in enumerate(boxes, 1):
        for len_s, ll in enumerate(b, 1):
            total += bn * len_s * focal[ll]
    return total

