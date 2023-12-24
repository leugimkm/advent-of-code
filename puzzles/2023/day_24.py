import sympy


class H:

    def __init__(self, sx, sy, sz, vx, vy, vz):
        self.sx = sx
        self.sy = sy
        self.sz = sz
        self.vx = vx
        self.vy = vy
        self.vz = vz
        self.a = vy
        self.b = -vx
        self.c = vy * sx - vx * sy

    def __repr__(self) -> str:
        return "H{" + f"a={self.a}, b={self.b}, c={self.c}" + "}"


def _f(s):
    return s.replace("@", ",").split(",")


def part_one(data):
    hs = [H(*map(int, _f(line))) for line in data]
    t = 0
    for i, hs1 in enumerate(hs):
        for hs2 in hs[:i]:
            a1, b1, c1 = hs1.a, hs1.b, hs1.c
            a2, b2, c2 = hs2.a, hs2.b, hs2.c
            if a1 * b2 == b1 * a2:
                continue
            x = (c1 * b2 - c2 * b1) / (a1 * b2 - a2 * b1)
            y = (c2 * a1 - c1 * a2) / (a1 * b2 - a2 * b1)
            if 2e14 <= x <= 4e14 and 2e14 <= y <= 4e14:
                if all(
                    (x - hs.sx) * hs.vx >= 0 and
                    (y - hs.sy) * hs.vy >= 0 for hs in (hs1, hs2)
                ):
                    t += 1
    return t


def part_two(data):
    hs = [tuple(map(int, _f(line))) for line in data]
    xr, yr, zr, vxr, vyr, vzr = sympy.symbols("xr, yr, zr, vxr, vyr, vzr")
    eq = []
    for i, (sx, sy, sz, vx, vy, vz) in enumerate(hs):
        eq.append((xr - sx) * (vy - vyr) - (yr - sy) * (vx - vxr))
        eq.append((yr - sy) * (vz - vzr) - (zr - sz) * (vy - vyr))
        if i < 2:
            continue
        ans = [
            soln for soln in sympy.solve(eq)
            if all(x % 1 == 0 for x in soln.values())
        ]
        if len(ans) == 1:
            break
    ans = ans[0]
    return ans[xr] + ans[yr] + ans[zr]
