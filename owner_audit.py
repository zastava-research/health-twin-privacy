# SPDX-License-Identifier: MIT
"""Offline receipt for one synthetic sleep report. Never opens a health database."""
from copy import deepcopy
from decimal import Decimal
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter_ns

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from scenario_edges import find_failure, scenario_rows, verify_failure_or_safety

CAP = F(2)
WORLDS = ("retain", "delete")
LEAVES = [["stop"], ["broad", "hold"], ["broad", "fine"]]
MINUTES = (350, 390, 430)
BANDS = ((360, 480), (420, 480))


def law(broad, fine):
    return [1-broad, broad-fine, fine]


SCENARIO = {"vertices": [
    {"retain": law(F(1,3), F(5,108)), "delete": law(F(3,5), F(1,24))},
    {"retain": law(F(1,3), F(5,36)), "delete": law(F(2,5), F(1,12))},
]}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def commitment():
    model = ["sleep-v1", SCENARIO, MINUTES, BANDS, LEAVES, CAP, "mean fine probability"]
    return sha256(encode(model).encode()).hexdigest()


def kernel(rate):
    require(0 <= rate <= 1, "bad eligible rate")
    rows = []
    for mean in MINUTES:
        broad, fine = (lo <= mean < hi for lo, hi in BANDS)
        p = rate if fine else F(0)
        rows.append([int(not broad), int(broad)-p, p])
    return rows


def guards(x, y, scenario=SCENARIO):
    policy = {"leaves": LEAVES, "retain": kernel(x), "delete": kernel(y)}
    return list(scenario_rows(policy, scenario, CAP, CAP))


def score(x, y):
    # Average fine-label probability, weighting the two worlds and two laws equally.
    return sum(v[w][2]*r for v in SCENARIO["vertices"]
               for w, r in zip(WORLDS, (x, y))) / 4


def display(value, places=5, *, scale=100):
    """Round only for display. All comparisons use the exact fractions."""
    return f"{Decimal(scale * value.numerator) / value.denominator:.{places}f}"


def upper(t):
    # With the first report fixed, one next-reply inequality is linear in x,y.
    # x * unit_ratio(t) <= CAP * y. Both utility coefficients are positive.
    require(0 <= t <= 1, "bad challenge weight")
    row, = (r for r in guards(F(1), F(1)) if r.node == ("broad", "fine")
            and r.direction == "retain" and r.scope == "next")
    unit_ratio = F(row.odds(0, 1, t))
    return score(min(F(1), CAP/unit_ratio), F(1))


def issue():
    x, y, t = F(1092,1217), F(1), F(13,32)
    return dict(model=commitment(), violation=find_failure(guards(F(1), F(1))),
                rates=[str(x), str(y)], challenge=str(t),
                lower=str(score(x, y)), upper=str(upper(t)))


def verify(receipt):
    require(type(receipt) is dict and set(receipt) ==
            {"model","violation","rates","challenge","lower","upper"}, "invalid fields")
    require(receipt["model"] == commitment(), "wrong model")
    # Start with the owner's local specification. Do not trust supplied coefficients.
    original = guards(F(1), F(1))
    w = receipt["violation"]
    require(type(w) is dict and set(w) == {"history","scope","favors","generators",
            "weight_on_second","multiplier","cap","residual"} and
            verify_failure_or_safety(original, w), "wrong violation")
    require(type(receipt["rates"]) is list and
            all(type(n) is str for n in receipt["rates"]+[receipt["challenge"]]),
            "expected strings for rational numbers")
    x, y = map(F, receipt["rates"])
    require(verify_failure_or_safety(guards(x, y), None), "unsafe repair")
    lower = score(x, y)
    ceiling = upper(F(receipt["challenge"]))
    require((str(lower), str(ceiling)) == (receipt["lower"], receipt["upper"]),
            "wrong bounds")
    require(0 <= ceiling-lower <= F(1,100000), "gap exceeds demo tolerance")
    return lower, ceiling


def routing(a):
    # Secretly choose between two safe public transcript laws with weights a,1-a.
    def mix(b, c):
        return [a*p+(1-a)*q for p,q in zip(law(b, b*F(3,4)), law(c, c*F(1,20)))]
    policy = {"leaves": LEAVES, "retain": [mix(F(1,5), F(1,5))],
              "delete": [mix(F(1,10), F(2,5))]}
    return list(scenario_rows(policy, {"vertices":[{"retain":[1],"delete":[1]}]}, CAP, CAP))


def sensitivity():
    """One named confirmation. All guards are affine in the recipient's p."""
    def passes(low, t, q):
        for p in (low, F(3,4)):
            for r, d in ((p*t, q), (1-p*t, 1-q)):
                if r > CAP*d or d > CAP*r:
                    return False
        return 0 <= t <= 1 and 0 <= q <= 1

    # Nominal p = 1/2, equal world weights. Old low endpoint gives q <= t/2.
    original = F(1), F(1,2)
    require(passes(F(1,4), *original) and not passes(F(1,5), *original),
            "old policy should fail after widening")
    t, q = F(10,11), F(4,11)
    require(passes(F(1,5), t, q), "wider-band repair failed")
    # At p=1/5 and 3/4 the necessary rows are -2t+5q <= 0, 3t-2q <= 2.
    # Combine their coefficients and right sides with nonnegative weights.
    bound = tuple(8*a + 9*b for a,b in zip((-2,5,0), (3,-2,2)))
    score = (t + 2*q)/4
    require(bound == (11,22,18) and score == F(bound[2],4*bound[0]),
            "named-rule upper bound missed")
    print("Separate named rule at p=1/2. Wider beliefs reduce the optimum from",
          F(1,2), "to", score, "for a loss of", F(1,2)-score)


def check():
    receipt = issue()
    for v in SCENARIO["vertices"]:
        require(verify_failure_or_safety(guards(F(1), F(1), {"vertices":[v]}), None),
                "endpoint did not pass")
    require(verify_failure_or_safety(guards(F(0), F(0)), None), "coarse fallback failed")
    lo, hi = verify(receipt)
    w = receipt["violation"]
    require(w["weight_on_second"] == "1/2" and w["multiplier"] == "20/9",
            "unexpected witness")
    def cumulative_at_witness(node):
        row, = (r for r in guards(F(1), F(1)) if r.node == node
                and r.direction == "retain" and r.scope == "whole")
        return F(row.odds(0, 1, F(w["weight_on_second"])))

    first = cumulative_at_witness(("broad",))
    cumulative = cumulative_at_witness(("broad", "fine"))
    before = score(F(1), F(1))
    require(first == F(2,3) and first * F(w["multiplier"]) == cumulative == F(40,27)
            and before == F(67,864), "sleep example changed")
    # The original rule confirms on every eligible occasion. Both scores use
    # the same equally weighted scenarios and worlds, including early stops.
    kept = lo / before
    per_million = (hi-lo) * 1_000_000
    require(kept == F(76539,81539) and 100*(hi-lo) < F("0.00044")
            and per_million < 5, "check the published sleep bounds")
    print("Sleep example. Both endpoints pass. Equal mixture fails after broad, then fine.")
    print(f"Odds multipliers: first {first}, second {w['multiplier']} "
          f"(above {w['cap']}), cumulative {cumulative}")
    print("Coarse only passes. Safe refinement rates R,D", *receipt["rates"])
    print("Chance of sending the narrower range (first rule fixed, equally weighted worlds and scenarios)")
    print(f"  Original, unsafe       {display(before)}%  ({before})")
    print(f"  Repaired, safe         {display(lo)}%  ({lo})")
    print(f"  Certified upper bound  {display(hi)}%  ({hi})")
    print(f"  Cost of this repair    {display(before-lo)} percentage points  ({before-lo})")
    print(f"  Truthful opportunities kept  {display(kept,2)}%  ({kept})")
    print(f"  Room for improvement   < 0.00044 percentage points "
          f"(upper bound {hi-lo}, about {display(hi-lo,7)} points)")
    print(f"  Expected gain per million exchanges: < 5 confirmations "
          f"(rescaled bound about {display(per_million,3,scale=1)}, no sampling).")
    for a in (F(0), F(1)):
        require(verify_failure_or_safety(routing(a), None), "unsafe component")
    mixed = routing(F(1,2))
    witness = find_failure(mixed)
    require(witness and witness["multiplier"] == "40/19" and
            verify_failure_or_safety(mixed, witness), "routing test failed")
    print("Separate hidden routing example failed as expected at 40/19.")
    for key, value in [("model","other"), ("rates",["1","1"]), ("lower","1"),
                       ("upper","0"), ("challenge","0"), ("multiplier","2")]:
        bad = deepcopy(receipt)
        if key == "multiplier":
            bad["violation"][key] = value
        else:
            bad[key] = value
        try:
            verify(bad)
        except ValueError:
            continue
        raise RuntimeError("mutation accepted: "+key)
    payload = encode(receipt)+"\n"
    times = []
    for _ in range(11):
        start = perf_counter_ns()
        verify(json.loads(payload))
        times.append(perf_counter_ns()-start)
    print("Six mutations rejected.", len(payload.encode()), "bytes.",
          "Median of 11 warm checks (ms)", round(median(times)/1e6, 3))
    sensitivity()


if __name__ == "__main__":
    args = sys.argv[1:]
    if args in ([], ["check"]):
        check()
    elif args == ["issue"]:
        print(encode(issue()))
    elif len(args) == 2 and args[0] == "verify":
        try:
            print("Verified", *map(str, verify(json.loads(Path(args[1]).read_text()))))
        except (ValueError, KeyError, TypeError, ZeroDivisionError, OSError) as exc:
            raise SystemExit(f"Rejected receipt. {exc}")
    else:
        raise SystemExit("Use check, issue, or verify FILE")
