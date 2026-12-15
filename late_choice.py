# SPDX-License-Identifier: MIT
"""Exact checks for one private bit and one later choice. Run with Python 3.10+."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def check_caps(retained, deleted, prior):
    """Check both possible replies locally and cumulatively at this prefix."""
    require(0 <= retained <= 1 and 0 <= deleted <= 1, "invalid probability")
    for r, d in ((retained, deleted), (1 - retained, 1 - deleted)):
        require(r <= 2 * d and d <= 2 * r, "incremental cap")
        require(prior * r <= 2 * d and d <= 2 * prior * r, "cumulative cap")


def check_support_bound():
    # A card with k active positions scores +1 per one, -2 per zero.
    for k in range(25):
        total = sum(comb(k, j) * max(0, 3 * j - 2 * k) for j in range(k + 1))
        require(2 * total <= 2**k, "small-card bound")
    # m <= 2 (5/4)^m for integers m >= 0. Check to 4, then use (m+1)/m <= 5/4.
    for m in range(5):
        require(m <= 2 * F(5, 4)**m, "exponential majorant")
    require((F(5, 4) + F(4, 5)**2) / 2 == F(189, 200), "moment")
    require(2 * F(189, 200)**25 < F(1, 2), "large-card bound")


def exhaustive_four():
    """Give every deterministic decoder its best encoder for the support objective."""
    words = list(product((0, 1), repeat=4))
    scores = [[sum(g * (3 * bit - 2) for g, bit in zip(card, x))
               for x in words] for card in words]
    best = max(sum(map(max, a, b)) for a, b in product(scores, repeat=2))
    require(best == len(words) // 2, "one-bit support from the 256 decoder pairs")


def gate(x, j, mode, amount):
    """Probability of attempting a confirmation if eligible, averaged over secret seeds."""
    n = len(x)
    if mode == "none":
        return F(0)
    if mode == "all":
        return F(1) if x[j] else amount
    if mode == "raw":
        # Pick an index before seeing x. On a miss use a data-independent coin.
        return (x[j] + (n - 1) * amount) / n
    if mode == "summary":
        # Both the mode coin and the subset are drawn before seeing x.
        cards = combinations(range(n), 4)
        hits = sum(j in card and sum(x[i] for i in card) >= 3 for card in cards)
        return (1 - amount) * F(x[j], n) + amount * F(hits, comb(n, 4))
    raise ValueError(mode)


def verify_policy(n, g, mode, amount, q, radius=F(0)):
    """Enumerate private words and each possible request, including TV stress endpoints."""
    require(n >= 4 and 1 <= g <= 2 and 0 <= amount <= 1 and radius >= 0, "invalid inputs")
    values = []
    # D(h)=1/3 realizes these two likelihood ratios for the prior public history h.
    # After the other history the device always withholds.
    for prior in (1 / g, g):
        check_caps(prior / 3, F(1, 3), F(1))
    for j in range(n):
        low = high = maximum = F(0)
        for x in product((0, 1), repeat=n):
            attempt = gate(x, j, mode, amount)
            require(0 <= attempt <= 1, "invalid attempt probability")
            maximum = max(maximum, attempt)
            low += attempt * (F(1, 4) if x[j] else F(1, 16))
            high += attempt * F(7, 8)
        low /= 2**n
        high /= 2**n
        slack = radius * maximum
        for r, prior in ((low, 1 / g), (high, g)):
            for perturbed in (max(F(0), r - slack), min(F(1), r + slack)):
                check_caps(perturbed, q, prior)
        values.append((max(F(0), min(low, high) - slack) + q) / 2)
    require(min(values) == max(values), "asymmetry between requests")
    return min(values)


def optimum(n, g, mode):
    """Analytic upper bound and a matching policy. No solver or floating-point threshold."""
    g = F(g)
    if g * g > F(8, 7) or mode == "none":
        return verify_policy(n, g, "none", F(0), F(0))
    ratio = (16 - 14 * g * g) / (14 * g * g - 4)
    if mode == "raw":
        hits = 1 / (2 * (1 - ratio))
        amount = ratio / ((1 - ratio) * (n - 1))
    elif mode == "summary":
        hits = 1 / (2 * (1 - 2 * ratio))
        amount = 2 * ratio / (1 - 2 * ratio)
    elif mode == "all":
        hits = F(n, 2)
        amount = ratio
    else:
        raise ValueError(mode)
    low = (4 + ratio) * hits / (16 * n)
    q = 2 * low / g
    score = verify_policy(n, g, mode, amount, q)
    require(score == (low + q) / 2, "witness misses upper bound")
    return score


def owner_check(g, target):
    """Report the least of the four tested permissions that meets a chosen floor."""
    if not 1 <= g <= 2 or not 0 <= target <= 1:
        raise ValueError("use a history factor from 1 to 2 and target probability from 0 to 1")
    print(f"Synthetic four-choice model, history factor {g}, target {target}")
    passing = []
    for mode in ("none", "raw", "summary", "all"):
        score = optimum(4, g, mode)
        print(f"{mode:8} {score!s:>16}  {float(score):.4%}")
        if score >= target:
            passing.append(mode)
    if passing:
        print("First passing option in the listed order:", passing[0])
    else:
        print("No tested option reaches the target, even with full recall.")
    if g * g > F(8, 7):
        print("The prior transcript leaves incompatible confirmation bounds.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", type=F, help="opposing history factors 1/g and g, e.g. 21/20")
    parser.add_argument("--target", type=F, default=F(7, 100), help="desired chance of confirmation")
    args = parser.parse_args()
    check_support_bound()
    exhaustive_four()
    if args.history is not None:
        owner_check(args.history, args.target)
        return
    if args.target != F(7, 100):
        parser.error("--target requires --history")
    modes = ("none", "raw", "summary", "all")
    print("Four flags, one request. Columns: prior g, no memory, raw bit, summary bit, all flags")
    for g in (F(1), F(21, 20), F(1069, 1000), F(107, 100)):
        row = [optimum(4, g, mode) for mode in modes]
        print(g, *row)
    for n in (4, 5, 8):
        require(optimum(n, F(1), "raw") == F(63, 256 * n), "raw value")
        require(optimum(n, F(1), "summary") == F(21, 64 * n), "summary value")
        require(optimum(n, F(1), "all") == F(63, 320), "full value")

    # Transfer mass inside the all-ones cell from eligible to ineligible.
    # This shift costs exactly radius in TV and breaks the nominal guarantee.
    radius = F(1, 200)
    require(radius <= F(1, 64), "insufficient mass for perturbation")
    shifted = F(7, 128) - radius * gate((1, 1, 1, 1), 0, "summary", F(2, 3))
    require(F(7, 64) > 2 * shifted, "nominal policy should fail")
    robust = verify_policy(4, F(1), "summary", F(2, 9), F(71, 960), radius)
    raw = verify_policy(4, F(1), "raw", F(1, 22), F(9, 128), radius)
    require(robust == F(71, 1280) > raw == F(27, 512), "robust separation")
    print("Joint TV radius 1/200: summary guaranteed at least", robust,
          "versus optimal raw", raw)


if __name__ == "__main__":
    main()
