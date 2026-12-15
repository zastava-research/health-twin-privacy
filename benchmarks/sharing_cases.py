# SPDX-License-Identifier: MIT
"""Development sizing only. Build six synthetic joint-design tasks. No optimization."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scenario_edges import find_failure, scenario_rows, verify_failure_or_safety

# Each pair gives counts in broad and in its fine subset out of 20.
# The same generator and mixture weight persist across all reports.
COUNTS = (
    {"retain": ((14,9), (12,4), (13,8)), "delete": ((12,6), (15,7), (12,5))},
    {"retain": ((12,4), (14,9), (12,5)), "delete": ((15,7), (12,6), (13,8))},
)
LABEL = ("withhold", "broad", "fine")


def joint(counts, common, paths):
    # With probability common a single uniform draw supplies every rank.
    slots = [tuple((i < b)+(i < f) for i in range(20)) for b, f in counts]
    shared = list(zip(*slots, strict=True))
    return [(1-common)*F(independent(path, slots), 20**len(slots))
            + common*F(shared.count(path), 20) for path in paths]


def independent(path, slots):
    value = 1
    for level, slot in zip(path, slots, strict=True):
        value *= slot.count(level)
    return value


def case(rounds, common):
    paths = list(product(range(3), repeat=rounds))
    vertices = [{w: joint(seq[:rounds], common, paths) for w, seq in g.items()}
                for g in COUNTS]
    return paths, {"vertices": vertices}


def replay(paths, scenario, visible):
    # Full precision at selected dates, withholding elsewhere, in both worlds.
    traces = [tuple(x if i in visible else 0 for i,x in enumerate(path)) for path in paths]
    kernel = [[int(y == row) for y in paths] for row in traces]
    policy = {"leaves": [list(map(LABEL.__getitem__, row)) for row in paths],
              "retain": kernel, "delete": kernel}
    rows = list(scenario_rows(policy, scenario, F(2), F(2)))
    witness = find_failure(rows)
    if not verify_failure_or_safety(rows, witness):
        raise RuntimeError("guard checks disagree")
    value = sum(mass*sum(trace) for g in scenario["vertices"] for law in g.values()
                for mass,trace in zip(law, traces, strict=True))/(8*len(paths[0]))
    return value, witness, len(rows)


if __name__ == "__main__":
    for n, weight in product((2,3), (F(0),F(1,2),F(3,4))):
        start = perf_counter()
        paths, scenario = case(n, weight)
        floor, bad, guards = replay(paths, scenario, {0})
        if bad:
            raise RuntimeError("registered first-only control is unsafe")
        ceiling, witness, _ = replay(paths, scenario, set(range(n)))
        expected = {2: (48,F(79,320),F(79,160)), 3: (156,F(79,480),F(39,80))}
        if ((guards,floor,ceiling) != expected[n] or witness is None or
            witness["scope"] != "whole" or witness["history"] != ["broad","fine"]):
            raise RuntimeError("sizing result changed")
        print(n, weight, guards, floor, ceiling,
              "full safe" if witness is None else (witness["scope"],witness["history"]),
              round(perf_counter()-start,3), "s")
