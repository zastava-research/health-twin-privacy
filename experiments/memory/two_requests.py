# SPDX-License-Identifier: MIT
"""Two late requests. Check constructive floors and global ceilings without a solver."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

ITEMS = range(4)
PAIRS = [(i, j) for i in ITEMS for j in ITEMS if i != j]
LAWS = list(product(("L", "H"), ("independent", "shared")))
RAW_CUTS = (0, 50, 77, 87, 1000)
CODE_CUTS = (0, 40, 75, 1000)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def tapes(raw):
    """Choose a card and a subset before the four flags are observed."""
    choices = ([(F(4, 449), "extra", 1), (F(1, 6), "retry", 1)] if raw else
               [(F(7, 90), "two", 4), (F(1, 6), "two", 3)])
    choices.append((1 - sum(c[0] for c in choices), "plain", 1))
    for weight, mode, size in choices:
        subsets = list(combinations(ITEMS, size))
        for subset in subsets:
            yield weight / len(subsets), mode, subset


def gates(mode, subset, x, i, j):
    """First attempt and attempt after W. The only remembered input is bit."""
    bit = sum(x[k] for k in subset) >= (2 if mode == "two" else 1)
    first, second = bit and i in subset, bit and j in subset
    if mode == "extra":
        second = not first and (bit or j not in subset)
    if mode == "retry" and not bit:
        first = i not in subset
        second = first and j not in subset
    return first, second


def retention(raw, i, j, level, coupling):
    # Paths in order AA, AW, WA, WW. AA is explicitly disabled.
    a = w = F(0)
    for weight, mode, subset in tapes(raw):
        for x in product((0, 1), repeat=4):
            g, k = gates(mode, subset, x, i, j)
            p, q = (F(1 + 3*x[t], 16) if level == "L" else F(7, 8)
                    for t in (i, j))
            joint = p*q if coupling == "independent" else min(p, q)
            a += weight * g * p / 16
            w += weight * k * (q - g*joint) / 16
    return (F(0), a, w, 1-a-w)


def mass(t, prefix):
    return sum(v for v, path in zip(t, ("AA", "AW", "WA", "WW"), strict=True)
               if path.startswith(prefix))


def check(r, d):
    require(min(*r, *d) >= 0 and sum(r) == sum(d) == 1, "path law")
    for child in ("A", "W", "AA", "AW", "WA", "WW"):
        x, y = mass(r, child), mass(d, child)
        u, v = mass(r, child[:-1]), mass(d, child[:-1])
        require(x <= 2*y and y <= 2*x, "prefix " + child)
        require(x*v <= 2*y*u and y*u <= 2*x*v, "increment " + child)


def floor(raw):
    require(sum(w for w, _, _ in tapes(raw)) == 1, "lottery")
    table = {(i, j, law): retention(raw, i, j, *law)
             for i, j in PAIRS for law in LAWS}
    # One common deletion law. These parameters are public design constants.
    _, a, l, _ = table[0, 1, ("L", "shared")]
    d = 2*a
    e = 2*l*(1-d)/(1-a)
    deleted = (F(0), d, e, 1-d-e)
    scores = []
    for i, after_a in PAIRS:
        for after_w in ITEMS:
            if after_w == i:
                continue
            for law in LAWS:
                r = table[i, after_a, law][:2] + table[i, after_w, law][2:]
                check(r, deleted)
                scores.append((r[1]+r[2]+d+e)/4)
    require(len(scores) == 36*4, "tree coverage")
    return min(scores)


# A truth table is a 16-bit mask. Complementing the table just swaps messages.
ONES = [sum(1 << x for x in range(16) if x >> i & 1) for i in ITEMS]
UP = [ONES[j] & ~ONES[i] for i, j in PAIRS]


def encoder_cells(raw):
    masks = ONES if raw else range(1 << 15)
    for mask in masks:
        yield tuple((m.bit_count(), tuple((m & b).bit_count() for b in ONES),
                     tuple((m & b).bit_count() for b in UP))
                    for m in (mask, 65535 ^ mask))


def prices(intervals, weights):
    """Multiply necessary inequalities by nonnegative integers. See the certificate format in README.md."""
    require(len(weights) == 56 and min(weights) >= 0, "invalid multiplier row")
    constant = scale = 0
    a, b, l, h = [], [], [], []
    for i, (low, high) in enumerate(intervals):
        # Cut endpoints are thousandths. 7000 clears 7, 2 and 1000.
        row = weights[14*i:14*i+14]
        p, q, r, s, t = row[:5]
        total = sum(row[5::3])
        scale += 4*7000*total
        a.append(7000*(2*p + total) - 24500*t)
        b.append(7000*(-q+r-s+t))
        constant += 7*high*s
        # Maximize residual d_i and e_ij coefficients over [0,1] after rounding.
        constant += max(0, 7000*(-p+2*q-r+total) + 7*(1000-high)*s)
        for z, y, w in zip(row[5::3], row[6::3], row[7::3], strict=True):
            l.append(7000*(z+2*y))
            h.append(-7000*w)
            constant += max(0, 7000*z - (7000+3*low)*y + 14*(1000-low)*w)
    require(scale > 0, "no objective weight")
    return constant, scale, a, b, l, h


def support(cells, a, b, l, h):
    """Exact maximum of a.aL+b.aH+l.wLS+h.wHI, in units of 1/1024."""
    best = 0
    for pair in cells:
        score = 0
        for size, ones, up in pair:
            for i in ITEMS:
                # The first gate is chosen without knowing the second index.
                closed = 0
                opened = 4*((size+3*ones[i])*a[i] + 14*size*b[i])
                for k in range(3*i, 3*i+3):
                    j = PAIRS[k][1]
                    # After W choose a separate gate for each requested j.
                    closed += max(0, (4*size+12*ones[j])*l[k] + 56*size*h[k])
                    opened += max(0, 12*up[k]*l[k] + 7*size*h[k])
                score += max(closed, opened)
        best = max(best, score)
    return best


def ceiling(raw, rows):
    cuts = RAW_CUTS if raw else CODE_CUTS
    cells = list(encoder_cells(raw))
    bounds = []
    for box in combinations_with_replacement(list(zip(cuts, cuts[1:])), 4):
        const, scale, *coeffs = prices(box, next(rows))
        best = support(cells, *coeffs)
        bounds.append(F(1024*const+best, 1024*scale))
    return max(bounds)


def two_raw_floor():
    """Choose two raw coordinates. Serve only the first request."""
    for i, _ in PAIRS:
        for level, _ in LAWS:
            a = F(0)
            for x in product((0, 1), repeat=4):
                p = F(1 + 3*x[i], 16) if level == "L" else F(7, 8)
                for subset in combinations(ITEMS, 2):
                    gate = x[i] if i in subset else F(1, 4)
                    a += p*gate/(16*6)
            d = F(21, 128)
            check((0, a, 0, 1-a), (0, d, 0, 1-d))
            require((a+d)/4 >= F(63, 1024), "two-raw floor")
    return F(63, 1024)


def main():
    lines = Path(__file__).with_name("multipliers.txt").read_text().splitlines()
    rows = iter([int(x) for x in line.split()] for line in lines if not line.startswith("#"))
    raw, summary = [(floor(flag), ceiling(flag, rows)) for flag in (True, False)]
    require(next(rows, None) is None, "unused multipliers")
    for name, (lo, hi) in [("raw", raw), ("summary", summary)]:
        require(lo <= hi, "inconsistent bounds")
        print(f"{name}: [{lo}, {hi}]  ({float(lo):.6%} to {float(hi):.6%})")
    low, high = summary[0]-raw[1], summary[1]-raw[0]
    print(f"gain (percentage points): [{100*low}, {100*high}]")
    print(f"rounded: {float(100*low):.6f} to {float(100*high):.6f}")
    require(F(55587, 10**6) <= raw[0] <= raw[1] <= F(56284, 10**6), "raw bracket")
    require(F(58134, 10**6) <= summary[0] <= summary[1] <= F(61736, 10**6), "summary bracket")
    require(F(18, 10000) < low <= high < F(62, 10000), "separation or threshold")
    require(raw[1] < F(57, 1000) <= summary[0] <= two_raw_floor(), "storage decision")
    print("Illustrative 5.7% target: minimum one coded bit or two raw flags.")
    print("Strict advantage certified. One percentage point ruled out.")


if __name__ == "__main__":
    main()
