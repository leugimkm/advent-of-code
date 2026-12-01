import math
from collections import deque


class Module:
    def __init__(self, name, type_, outputs) -> None:
        self.name = name
        self.type = type_
        self.outputs = outputs
        self.memory = "off" if type_ == "%" else {}

    def __repr__(self) -> str:
        return (
            self.name
            + "{type="
            + self.type
            + ",outputs="
            + ",".join(self.outputs)
            + ",memory="
            + str(self.memory)
            + "}"
        )


def _parse(data):
    modules = {}
    broadcaster_targets = []
    for line in data:
        L, R = line.strip().split(" -> ")
        outputs = R.split(", ")
        if L == "broadcaster":
            broadcaster_targets = outputs
        else:
            _type = L[0]
            name = L[1:]
            modules[name] = Module(name, _type, outputs)
    for name, module in modules.items():
        for output in module.outputs:
            if output in modules and modules[output].type == "&":
                modules[output].memory[name] = "lo"
    return modules, broadcaster_targets


def part_one(data):
    modules, broadcaster_targets = _parse(data)
    lo = hi = 0
    for _ in range(1_000):
        lo += 1
        q = deque([("broadcaster", x, "lo") for x in broadcaster_targets])
        while q:
            origin, target, pulse = q.popleft()
            if pulse == "lo":
                lo += 1
            else:
                hi += 1
            if target not in modules:
                continue
            module = modules[target]
            if module.type == "%":
                if pulse == "lo":
                    module.memory = "on" if module.memory == "off" else "off"
                    outgoing = "hi" if module.memory == "on" else "lo"
                    for x in module.outputs:
                        q.append((module.name, x, outgoing))
            else:
                module.memory[origin] = pulse
                outgoing = (
                    "lo" if all(x == "hi" for x in module.memory.values()) else "hi"
                )
                for x in module.outputs:
                    q.append((module.name, x, outgoing))
    return lo * hi


def part_two(data):
    modules, broadcaster_targets = _parse(data)
    (feed,) = [n for n, module in modules.items() if "rx" in module.outputs]
    cycle_lenghts = {}
    seen = {n: 0 for n, module in modules.items() if feed in module.outputs}
    presses = 0
    while True:
        presses += 1
        q = deque([("broadcaster", x, "lo") for x in broadcaster_targets])
        while q:
            origin, target, pulse = q.popleft()
            if target not in modules:
                continue
            module = modules[target]
            if module.name == feed and pulse == "hi":
                seen[origin] += 1
                if origin not in cycle_lenghts:
                    cycle_lenghts[origin] = presses
                else:
                    assert presses == seen[origin] * cycle_lenghts[origin]
                if all(seen.values()):
                    x = 1
                    for cycle_lenghts in cycle_lenghts.values():
                        x = x * cycle_lenghts // math.gcd(x, cycle_lenghts)
                    return x
            if module.type == "%":
                if pulse == "lo":
                    module.memory = "on" if module.memory == "off" else "off"
                    outgoing = "hi" if module.memory == "on" else "lo"
                    for x in module.outputs:
                        q.append((module.name, x, outgoing))
            else:
                module.memory[origin] = pulse
                outgoing = (
                    "lo" if all(x == "hi" for x in module.memory.values()) else "hi"
                )
                for x in module.outputs:
                    q.append((module.name, x, outgoing))
