from hashlib import md5


def _parse(data):
    return data[0]


def _f(data, n, s=1):
    while True:
        ss = data + str(s)
        m = md5(ss.encode())
        if m.hexdigest().startswith("0" * n):
            break
        s += 1
    return s


def part_one(data):
    data = _parse(data)
    return _f(data, 5)


def part_two(data):
    data = _parse(data)
    return _f(data, 6)
