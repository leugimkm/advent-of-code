def part_one(data):
    r = 0
    for s in data:
        x = sum(c in "aeiou" for c in s) >= 3
        y = any(s[i] == s[i + 1] for i in range(len(s) - 1))
        z = not any(c in s for c in ("ab", "cd", "pq", "xy"))
        r += x and y and z
    return r


def part_two(data):
    r = 0
    for s in data:
        x = False
        for i in range(len(s) - 1):
            a = s[i : i + 2]
            for j in range(i + 2, len(s) - 1):
                b = s[j : j + 2]
                if a == b:
                    x = True
                    break
        y = any(s[i] == s[i + 2] for i in range(len(s) - 2))
        r += x and y
    return r
