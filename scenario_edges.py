# SPDX-License-Identifier: MIT
"""Audit a fixed release tree over a convex hull of paired recipient scenarios."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations

from knowledge_region import dot, prefix_masses, probability


@dataclass(frozen=True)
class Row:
    node: tuple
    scope: str
    direction: str
    child: tuple
    other: tuple
    parent: tuple
    other_parent: tuple
    cap: F

    def residual(self, i, j):
        # The two diagonal entries and two cross entries form a homogeneous quadratic.
        return self.child[i]*self.other_parent[j] - self.cap*self.other[i]*self.parent[j]

    def odds(self, i, j, t):
        def mix(a):
            return (1-t)*a[i]+t*a[j]
        numerator = mix(self.child)*mix(self.other_parent)
        denominator = mix(self.other)*mix(self.parent)
        if denominator:
            return str(numerator/denominator)
        return "unbounded" if numerator else "undefined"


def evidence(vertex, world):
    # Opportunity to observe the declared outside signal before this exchange.
    chance = F(vertex.get("evidence_"+world,1))
    if not 0<chance<=1:
        raise ValueError("outside evidence must be possible in both protected worlds")
    return chance


def evidence_spread(scenario):
    ratios = [evidence(v,"retain")/evidence(v,"delete") for v in scenario["vertices"]]
    return [str(min(ratios)),str(max(ratios))]


def scenario_rows(policy, scenario, whole, next_reply):
    leaves = [tuple(x) for x in policy["leaves"]]
    if any(not all(isinstance(s,str) and s for s in leaf) for leaf in leaves):
        raise ValueError("invalid public label")
    r, d = policy["retain"], policy["delete"]
    _, kernels = prefix_masses(leaves, (*r, *d))
    vertices = scenario["vertices"]
    if not vertices:
        raise ValueError("empty knowledge scenario")
    priors = [(probability(v["retain"]), probability(v["delete"])) for v in vertices]
    if any(len(a)!=len(r) or len(b)!=len(d) for a,b in priors):
        raise ValueError("scenario and policy state spaces differ")
    nodes = {h:(tuple(evidence(v,"retain")*dot(a,k[:len(r)]) for v,(a,_) in zip(vertices,priors)),
                tuple(evidence(v,"delete")*dot(b,k[len(r):]) for v,(_,b) in zip(vertices,priors)))
             for h,k in kernels.items()}
    for h in sorted((n for n in nodes if n), key=lambda n:(len(n),n)):
        for mode, cap, par in (("whole",whole,()),("next",next_reply,h[:-1])):
            for i, direction in enumerate(("retain","delete")):
                yield Row(h,mode,direction,nodes[h][i],nodes[h][1-i],nodes[par][i],nodes[par][1-i],cap)


def pairs(n):
    return combinations(range(n),2) if n>1 else ((0,0),)


def segment_peak(a,m,c):
    """Maximum of a(1-t)^2 + m t(1-t) + c t^2 over the unit interval."""
    curvature = a-m+c
    candidates = [(a,F(0)),(c,F(1))]
    if curvature < 0:
        t = (2*a-m)/(2*curvature)
        if 0<t<1:
            candidates.append((a*(1-t)**2+m*t*(1-t)+c*t*t,t))
    return max(candidates)


def signs(row,i,j):
    return row.residual(i,i),row.residual(i,j)+row.residual(j,i),row.residual(j,j)


def vertex_suffices(row):
    # Proportional parent laws make the signed conditional guard affine up to a
    # nonnegative factor. Shared support is checked by the cumulative parent rows.
    p,q = row.parent,row.other_parent
    k = next((i for i in range(len(p)) if p[i] and q[i]),None)
    return k is not None and all(x*q[k]==y*p[k] for x,y in zip(p,q))


def find_failure(rows):
    for row in rows:
        n = len(row.child)
        tests = ((i,i) for i in range(n)) if vertex_suffices(row) else pairs(n)
        for i,j in tests:
            residual,t = segment_peak(*signs(row,i,j))
            if residual>0:
                return {"history":list(row.node),"scope":row.scope,"favors":row.direction,
                        "generators":[i,j],"weight_on_second":str(t),
                        "multiplier":row.odds(i,j,t),"cap":str(row.cap),"residual":str(residual)}
    return None


def safe_by_sign(row):
    # Independent verifier uses a discriminant sign test, even when parents are proportional.
    for i,j in pairs(len(row.child)):
        a,m,c = signs(row,i,j)
        if a>0 or c>0 or (m>0 and m*m>4*a*c):
            return False
    return True


def verify_failure_or_safety(rows, witness):
    for row in rows:
        if safe_by_sign(row):
            continue
        if not isinstance(witness,dict) or (witness["history"],witness["scope"],witness["favors"]) != (
                list(row.node),row.scope,row.direction):
            return False
        i,j = witness["generators"]
        if any(type(x) is not int or not 0<=x<len(row.child) for x in (i,j)):
            return False
        t = F(witness["weight_on_second"])
        a,m,c = signs(row,i,j)
        residual = (1-t)**2*a+t*(1-t)*m+t*t*c
        return (0<=t<=1 and residual>0 and witness["residual"]==str(residual)
                and witness["multiplier"]==row.odds(i,j,t) and witness["cap"]==str(row.cap))
    return witness is None
