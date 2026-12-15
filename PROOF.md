<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Why one bit helps twice, but gains less than one percentage point

This is a finite synthetic result. The target was set before the calculation. The checker uses exact arithmetic. No optimality claim is made for either displayed policy.

## Experiment

Compare inclusion $R$ and omission $D$ of a designated day. The coach knows provisional reports prepared without the day. The device knows which world it serves. In $R$ it sees four independent fair flags $X$ at expiry. It keeps either one raw coordinate selected **before** observing $X$ or an arbitrary one-bit function. A secret data-independent tape can randomize the entire policy, including the coordinate, across both stages. Its position cannot encode additional data. The bit is read-only. In $D$ any causal reply law common to all scenarios is allowed.

Each new request supplies the index and a fresh eligibility bit. An eligible draft may be confirmed (A) or withheld (W). Otherwise W is compulsory. In $D$ every draft is eligible. No private information about an earlier eligibility survives except through the public history. Fixing the tape therefore leaves a first gate and a continuation gate depending on the message and the observed requests and replies. The gates decide whether to confirm **if** eligible. No future request is known at expiry.

For index $i$, the retained eligibility probability given the word is $p_i=(1+3X_i)/16$ in L and $7/8$ in H. In each scenario use either independent uniform thresholds or one shared uniform threshold. Thus joint eligibility for distinct $i,j$ has probability $p_i p_j$ or $\min(p_i,p_j)$. Use their convex hull. The tape is independent of these thresholds. Past public evidence is neutral. The coach asks $i$ and specifies a different next index after each reply, giving $4\cdot3\cdot3=36$ trees. There is no additional private signal in the choice of query, timing or delivery.

For every path prefix $h$ and next symbol $y$, check in both directions

$$
R(hy)\le2D(hy),\qquad R(hy)D(h)\le2D(hy)R(h).
$$

The first cap forces common support. On unreachable branches use the written inequalities, with no division by zero. The same D law across scenarios makes both tests linear in the retained path law. Hence checking the four corners covers mixtures, even after conditioning. The objective $v$ is the minimum over trees and laws of the **expected fraction of two requests confirmed**, giving each world weight one half. In particular divide the sum of expected counts by four. A mixture of trees chosen independently cannot reduce this guarantee.

## No double confirmation

Under independent thresholds, for each fixed word and tape the AA gates on a particular path are identical across L and H. If open, the ratio of eligibility probabilities is at least $(7/2)^2=49/4$. Thus $49 R_L(AA)\le4 R_H(AA)$. The shared omission law implies $R_H(AA)\le4 R_L(AA)$. Both must vanish. Every word has positive mass and the independent thresholds give positive joint eligibility everywhere. Consequently the AA gates are closed almost surely, also under shared thresholds. This argument permits full recall of the original word. It rules out two confirmations, not a single confirmation after W.

## Attainable policies

In each row, choose a uniform subset $S$ of the indicated size before seeing $X$. Always withhold after A. Let $G_i$ be the first gate and $K_{ij}$ the gate after W. The plain card saves the flag at a uniform index $r$ and opens a gate just when its requested index equals $r$ and the saved value is one.

* **Raw**. Use probability $4/449$ for the extra card and $1/6$ for the retry card. Use plain otherwise. Extra keeps the plain first gate. After W it opens if that gate was closed and either the saved bit is one or $j\ne r$. Retry acts as plain when the bit is one. When zero, it opens first for $i\ne r$ and after W for $i\ne r$ and $j\ne r$.
* **Summary**. Use probability $7/90$ for $|S|=4$, $1/6$ for $|S|=3$, and plain otherwise. For either subset card, save whether at least **two** flags in $S$ are one. Open either gate when the saved bit is one and its requested index belongs to $S$.

For each card and word, the retained masses of AW and WA are $G_i p_i$ and $K_{ij}(p_j-G_i p_{ij})$. Average these masses over words and cards. Denote the L shared masses by $a,l$. Both constructions are exchangeable. Use the same omission masses $d=2a$ for AW and $e=2l(1-d)/(1-a)$ for WA everywhere. These are unconditional masses, so the second gate in D after W opens with probability $e/(1-d)$. WW takes the remainder.

| Policy | $a$ | $l$ | $d$ | $e$ | Achieved score |
|---|---:|---:|---:|---:|---:|
| Raw | 21/512 | 7833/229888 | 21/256 | 1840755/28218752 | 6274485/112875008 |
| Summary | 707/15360 | 1499/46080 | 707/7680 | 10452527/168802560 | 78505997/1350420480 |

The floor function checks all four histories and both first replies for each tree and each law. Shared threshold after an unsuccessful attempt can make a second confirmation especially unlikely in L. The independent H case can still give it appreciable mass. This makes using a simple single-request optimum twice unsafe.

## Global ceiling without assuming an optimal symmetric policy

Write $a_i,b_i,d_i$ for first confirmation probabilities in L, H, D. Let $l_{ij}$ be WA mass in L shared, $h_{ij}$ in H independent, $e_{ij}$ in D. These are unconditional. Because AA is impossible, the continuation after A carries no additional utility. A policy satisfying the full test must satisfy the following subset of constraints. Dropping others can only increase the ceiling.

First $7a_i/2\le b_i\le2d_i\le4a_i$, so $a_i\le d_i\le b_i$. Also $a_i\le1/4$. For each first index define

$$
k_i=(b_i-d_i)/(1-d_i)\in[0,1].
$$

For a bin $u\le k_i\le v_+$ we have $b_i-(1-v_+)d_i\le v_+$. Since $3b_i+7a_i\le5b_i\le10d_i$, we have $d_i-a_i\ge3(b_i-d_i)/7$. Therefore

$$
\frac{1-a_i}{1-d_i}\ge1+3u/7,\qquad
\frac{1-b_i}{1-d_i}\le1-u.
$$

Apply the incremental WA caps in opposite directions to obtain two **linear** necessary inequalities. Together with the L shared utility constraint, the exact row order for the checker is

| Rows per first index | Left sides, each at most zero |
|---|---|
| Five parent rows | $d_i-2a_i,\ b_i-2d_i,\ d_i-b_i,\ b_i-(1-v_+)d_i-v_+,\ 7a_i/2-b_i$ |
| Three per $j\ne i$ in increasing order | $4v-a_i-d_i-l_{ij}-e_{ij},\ (1+3u/7)e_{ij}-2l_{ij},\ h_{ij}-2(1-u)e_{ij}$ |

Sort the four bins by **renaming** the four items. This keeps every ordered pair and all possible encoders. No mixing or averaging of asymmetric policies is used. Raw cuts in thousandths are 0, 50, 77, 87, 1000. Summary cuts are 0, 40, 75, 1000. Nondecreasing bin tuples in lexicographic order give 35 and 15 boxes. Every possible policy is covered. These cuts tune proof precision only.

## Certificate format and verification

Each of the 50 data lines in prices.txt supplies 56 nonnegative integer multipliers for one box, raw first. For each of four first indices the five parent rows precede the nine child rows. Multiply the inequalities by these numbers, sum and move every term except the objective to the right. The checker clears denominators with 7000. Bound each residual coefficient of a D mass by its positive part because each mass lies in $[0,1]$. This also handles rounded multipliers safely.

The remaining right side is a constant plus a linear score on $a,b,l,h$. Fix the entire independent tape. A raw encoder is one of four coordinate masks. A general encoder is a partition of the sixteen words into two cells, including empty cells. Swapping the two names leaves the optimal score unchanged, giving 32,768 representatives. For each cell with size $m$, counts $n_i$ of ones and counts $u_{ij}$ of $(0,1)$, the contributions in units of $1/1024$ are

| First gate | $a_i$ | $b_i$ | $l_{ij}$ if second gate opens | $h_{ij}$ if second gate opens |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | $4m+12n_j$ | $56m$ |
| 1 | $4(m+3n_i)$ | $56m$ | $12u_{ij}$ | $7m$ |

Example for an open first gate. Under L shared, $p_j-\min(p_i,p_j)=3/16$ exactly on a 0-to-1 pair and zero otherwise. Each word weighs $1/16$, giving $12/1024$ per such pair. Under H independent the probability is $(7/8)(1/8)$ times the word weight, giving $7/1024$.

For each first gate value maximize the second contribution separately for each successor by taking its positive part. Only then take the better first gate, so it cannot depend on the unknown next request. Sum over first indices and cells and maximize over masks. This bounds every fixed tape and hence their average. The privacy rows are imposed on the average policy, never on each tape separately. Divide by the positive objective coefficient and take the largest box bound.

Multiplier search used a floating-point LP with column generation. A search can start with silence, solve the rows over a lottery of current tables, then add a maximizing mask and gates from the linear score until the bound is satisfactory. Prices can be replaced by any nonnegative integers. The replay only needs a valid upper bound and verifies it directly over the entire policy class. No unverified optimization output enters the conclusion.

## Decision

| Class | Achieved lower bound | Certified global upper bound |
|---|---:|---:|
| Raw | 6274485/112875008 | 12007121/213332992 |
| Summary | 78505997/1350420480 | 79021915/1279997952 |

Subtract raw upper from summary lower and raw lower from summary upper. The optimal gain lies strictly between **0.18 and 0.62 percentage points**. The pre-existing one-point hypothesis is false in this benchmark. Neither arm's exact optimum is claimed. Changing the retention model, fresh input, scenario family, seed access, retry rule or timing can change the answer.

## What the bounds let the owner decide

For any service floor strictly above the raw ceiling and at most the summary floor, including 5.7%, no raw bit can meet it. Zero bits cannot outperform a raw bit. Two raw flags suffice. Choose a uniform pair and serve only the first request. For a selected coordinate open on a one. For an unselected coordinate open with probability $1/4$. The gate probabilities conditional on a one or zero are $1/2+(1/2)(1/4)=5/8$ and $(1/2)(1/4)=1/8$. Thus first confirmation masses are $21/256$ in L and $21/64$ in H. Set D to $21/128$. After the first reply, withhold deterministically. All guards pass and the worst fraction is $(21/256+21/128)/4=63/1024$. The minimum memory in that interval is exactly one coded bit or two preselected raw flags. The guarantee is averaged across deadlines. A service that must handle the second request at a positive rate has a different constraint.
