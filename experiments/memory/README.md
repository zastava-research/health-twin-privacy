<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Is one bit of memory worth keeping?

A coach will ask the twin to validate one or two of four draft reports. Access to the original checks expires before the coach picks a report. If the owner permits one bit of data-dependent memory, should the twin keep an original flag or encode a summary?

| Requests | Best raw bit | Best derived bit (raw allowed) |
|---|---:|---:|
| [One request](#one-request) | 6.1523% | 8.2031% |
| [Two requests](#two-requests) | 5.5588% to 5.6283% | 5.8134% to 6.1736% |

The score is the worst-case expected fraction of confirmations, with equal weight on including and omitting the day. The table rounds the exact results below. One request has a matching proof of optimality. For two requests the checker provides achievable rates and upper bounds. The second request may depend on the first reply. The gain is strictly between **0.18 and 0.62 percentage points**, ruling out the original prediction of at least one point. The illustrative 5.7% service target was chosen after computing the bounds.

This synthetic comparison uses its own information constraints and score. The [sleep audit and joint planning benchmarks](../../README.md) address a different decision. Here the privacy limits apply to visible replies, including refusals. The model permits data-independent private randomness. It gives no guarantee about exposure of the stored bit or erasure of the original records.

## Reproduce the comparison

Run from the repository root with Python 3.10+ and the standard library.

~~~sh
python3 -I -S experiments/memory/late_choice.py
python3 -I -S experiments/memory/two_requests.py
~~~

- [One-request checker](late_choice.py) calculates the optimum, a history cutoff and sensitivity to distribution shifts.
- [Two-request checker](two_requests.py) uses the [integer multipliers](multipliers.txt) and enumerates all binary partitions up to relabelling. See the [certificate format](#certificate-format-and-verification).
- [LateChoice.lean](LateChoice.lean) checks selected one-request bounds, the four-flag mask calculation and the no-double-confirmation implication. [TwoRequests.lean](TwoRequests.lean) checks two linear cuts and the final implication given rounded bounds. The probabilistic reduction, parser and Python enumerations remain outside Lean. Run `sh reproduce.sh` from the repository root for the full check.

## One request

**What should one bit remember before the next request is known?**

**Decision.** A twin has compared several provisional reports with and without a designated day's data. The owner will close access to the comparison results today. Only tomorrow will a coach request one final check. Can a single derived bit support more truthful confirmations than any one of the original bits? In the synthetic family below the answer is yes. A second finding gives a point at which even keeping all the results buys nothing.

### Try an owner decision

Run from the repository root. The optional target of 7% illustrates the calculation.

~~~sh
python3 -I -S experiments/memory/late_choice.py --history 1 --target 7/100
python3 -I -S experiments/memory/late_choice.py --history 21/20 --target 7/100
python3 -I -S experiments/memory/late_choice.py --history 107/100 --target 7/100
~~~

The first case passes with a summary bit. The second needs full recall among the listed choices. The third cannot support a positive rate. Two- and three-bit summaries are outside the comparison. The script orders raw before derived when both pass for convenience. They use the same persistent bit count and need not be equally sensitive. The history factor is model input, not a measured attribute of a person. The command without arguments also runs the TV stress test.

### What changes at the retention deadline

The earlier theorem concerns whether one specified path can have **any** positive mass. Its private construction already admits a streaming implementation for that path under its shared-past assumption. Sample the target word on a data-independent tape, then keep one bit saying whether every flag so far matches the target. An arbitrarily small probability qualifies. This observation motivates asking for a useful rate when the *choice* of the later task is unknown.

For a **single known follow-up**, a stronger reduction applies. Freeze a public history, draw fresh coins, and suppose an encoder sees the entire earlier word $X$ at expiry. Later it receives only an eligibility bit $E$ and may confirm only if $E=1$. For any full-memory policy, compute $g(x)$, its chance of confirming on input $(x,1)$, averaging over its coins. Save a Bernoulli bit of mean $g(x)$. Confirm if the stored bit and $E$ are both one. The conditional output law is identical on every input, so it preserves utility, refusals and both privacy checks for every scenario, including unequal earlier distributions. The deletion device can retain its original answer law. This charges persistent data-dependent state across the cutoff. It does not bound temporary computation before expiry. Additional private inputs at query time or several subsequent uses require a new analysis.

### Threat model and workload

- The protected fact is whether a designated day was included in the computation ($R$) or omitted ($D$). Permission to keep a summary is a separate choice made before seeing $X$. The coach sees the draft, previous releases, request identity, deadline, confirmation and withholding. The guarantee concerns disclosure to that coach. The stored bit itself may be sensitive.
- At a registered public prefix $h$, $X$ is a vector of $n\ge4$ earlier private checks. They could concern provisional sleep, steps, active minutes and distance bins. After expiry the controller gets one index $j$ and one fresh binary comparison $E_j$ from a restricted computation. That computation checks whether the chosen finalized bin agrees with its draft prepared without the day. Under $D$ it always agrees. Access to old inputs, an extra cached value, or a fresh comparison that encodes more than this bit changes the model. The restriction is an interface assumption, not a proof of physical erasure.
- One request is made independently of hidden data and coins given $h$. The receiver can choose any index. All indices must pass, and the score is the **minimum over indices and scenarios** of the mean of the two worlds' confirmation probabilities, conditional on reaching $h$. Equal world weights define a utility preference. A draft must still need validation. We study a single follow-up, with no second attempt.
- A hidden random seed independent of the data and scenario may be shared across the cutoff. For a fixed seed the encoder writes one bit and the decoder has two possible sets of indices on which it attempts confirmation if eligible. The raw-bit comparator chooses its index using the seed before seeing $X$, then may use any decoder. A data-dependent stored index would itself carry information. Every class has a common deletion rule per index. The earlier public transcript is fixed, and the new seed is fresh given that transcript.
- Two synthetic recipient scenarios, L and H, share independent fair earlier bits conditional on $h$ under retention. Given $X$, the retained chance of $E_j=1$ is $1/4$ if $X_j=1$ and $1/16$ otherwise in L, and $7/8$ everywhere in H. No joint law of future comparisons is needed for one request. These values make the bounds calculable. They are **not fitted wearable frequencies**.
- The previous transcript has likelihood ratio $\ell=P_R(h)/P_D(h)$ equal to $1/g$ in L and $g$ in H, with $1\le g\le2$. This describes evidence already released by the twin. A recipient's external prior odds are separate. One valid prefix has $P_D(h)=1/3$ and $P_R(h)=\ell/3$, with a constant final refusal on the other branch. Both first-step outcomes pass both caps. At $h$, for each reply with conditional probabilities $r,d$ impose $d/2\le r\le2d$ and $d/2\le\ell r\le2d$. Apply the same checks to $1-r,1-d$. With a fixed deleted law, arbitrary mixtures of the two full scenarios pass by summing joint inequalities and averaging conditional ones with the updated weights.

### Exact frontier for every menu size of at least four

Let $G_j$ denote the decoder gate evaluated as if $E_j=1$. Take expectations over $X$ and the private seed. Put $T_j=E[X_jG_j]$, $F_j=E[(1-X_j)G_j]$, and $T=\sum_j T_j$, $F=\sum_j F_j$. A gate on a zero flag is allowed because truth is determined by the later $E_j$. For index $j$,

$$
r_L=(4T_j+F_j)/16,\qquad r_H=7(T_j+F_j)/8.
$$

The same deleted confirmation probability $q_j$ must obey $g r_H/2\le q_j\le2r_L/g$. Hence

$$
14g^2(T_j+F_j)\le 4(4T_j+F_j).
$$

**How to read the likelihood ratio.** A positive response is only available when truthful. In H even the least revealing selected group is eligible at least $3.5$ times as often as in L. At $g=1$ the same deleted answer can accommodate a fourfold difference. As earlier evidence pulls the two scenarios in opposite directions, the available factor shrinks to $4/g^2$. No choice of private memory can help once it drops below $3.5$.

**Cutoff.** If $g>\sqrt{8/7}$, all gates have zero mass even with full recall. For smaller $g$ including equality, write $\alpha=(16-14g^2)/(14g^2-4)\in[0,1/5]$. Every policy must have $F_j\le\alpha T_j$. The following table gives the **exact optimum** for each permission, with $T_*$ taken from the table.

$$
V=\frac{(1+2/g)(4+\alpha)T_*}{32n}.
$$

| Persistent permission | Necessary bound | $T_*$ | Attaining rule before the eligibility check |
|---|---|---|---|
| No private state | $F=T$ | $0$ | Withhold |
| One preselected raw flag | $T-F\le1/2$ | $1/[2(1-\alpha)]$ | Pick a uniform index. On a match use its bit. On a miss open with probability $\alpha/[(1-\alpha)(n-1)]$. |
| Any one-bit summary | $T-2F\le1/2$ | $1/[2(1-2\alpha)]$ | With probability $2\alpha/(1-2\alpha)$ select four indices uniformly and store whether at least three flags are one. Open only inside that subset when the bit is one. Otherwise store a single uniform flag and open only at that index when it is one. |
| All flags | $T\le n/2$ | $n/2$ | Open on $X_j=1$ and with probability $\alpha$ otherwise. |

**Upper bound.** The minimum score is at most the average across indices in L. Substitute $q_j\le2r_L/g$ and $F\le\alpha T$. No state makes $G_j$ independent of $X_j$. With one raw bit, for each fixed seed only the selected coordinate can have positive $T_j-F_j$, at most $1/2$. Full recall has $T_j\le1/2$. The remaining bound for arbitrary one-bit encoders is proved below.

**Attainment.** The raw single-index rule without miss attempts has $(T,F)=(1/2,0)$. The four-index threshold rule has $(T,F)=((4\cdot3+4)/16,4/16)=(1,1/4)$. Mixing as shown attains $F=\alpha T$ and the stated $T_*$. The other rows follow by counting the two possible values of each bit. Each rule is symmetric across indices. Set $q_j=2r_L/g=g r_H/2$. Both confirmation intervals hold. For refusals, $r_L\le q_j\le r_H$, $q_j\le21/80$ and $r_H\le21/40$. In L the larger refusal mass is at most twice the smaller since $1-q_j>1/2$, and the reverse cumulative inequality follows from $1/g\ge1/2$. In H, $(1-r_H)/(1-q_j)\ge1/2$ follows from $2r_H-q_j\le3r_H/2<1$. Its cumulative upper bound follows from $g\le2$. All denominators are positive for the nonsilent policies.

#### Why every one-bit encoder satisfies the bound

Fix the seed including the decoder's coins for each possible query. Each stored bit selects one of two index sets. An index scores $+1$ for a one and $-2$ for a zero if selected. Even an unrestricted encoder earns at most the larger of the two set scores. Common indices add the same random score to both and contribute a nonpositive expectation. Remove them. For disjoint sets of sizes $a,b$ put $k=a+b$. Write the scores as $U,V$. Then

$$
E\max(U,V)=-k/4+\tfrac12 E|U-V|,\qquad
U-V\ \overset{d}{=}\ (b-a)/2+(3/2)\sum_{i=1}^{k}Z_i,
$$

where the $Z_i$ are independent uniform signs. The absolute-value expectation is convex and even in the offset. Its maximum on $[-k/2,k/2]$ occurs at an endpoint, equivalent to comparing an empty set with a set of size $k$. The resulting expectation is

$$
2^{-k}\sum_{j=0}^k {k\choose j}\max(0,3j-2k)\le1/2.
$$

For $0\le k<25$ the Python checker evaluates this sum with integers. For larger $k$, $\max(0,m)\le2(5/4)^m$ on the integers, by direct checks to four and induction. Taking expectations gives $2(189/200)^k<1/2$ for $k\ge25$. Averaging over the seed proves the bound. Lean separately enumerates all $16^2$ decoder pairs at $n=4$, granting each the better choice on all 16 inputs.

#### Numerical interpretation and sensitivity

| Earlier evidence $g$, four possible requests | No bit | Best raw bit | Best one-bit summary | All four |
|---|---:|---:|---:|---:|
| 1 | 0% | 6.1523% | 8.2031% | 19.6875% |
| 1.05 | 0% | 4.8336% | 5.0986% | 18.3790% |
| 1.07 | 0% | 0% | 0% | 0% |

At $g=1$, the summary wins by **2.0508 percentage points** over the best raw bit. Both rates decay as $1/n$. At the cutoff $\alpha=0$, so the one-bit policies tie at a positive rate before both become silent. Increasing $g$ changes the previous disclosure in the model. The cutoff is specific to these opposing likelihood ratios and scenario probabilities.

### Stress test with uncertainty in all joint cells

Set $g=1,n=4$. For each index and scenario allow a total variation ball of radius $\delta=1/200$ around the joint law of $(X,E_j)$. This allows changes in earlier marginals and correlations. Evaluate the worst index and scenario, including all shifts. The seed remains independent. The balls are stress tests, with no claim of population coverage.

The nominal optimum has $r_L=7/128$, $q=7/64$. Moving $1/200$ from $(1111,1)$ to $(1111,0)$ in L is feasible since the source has probability $1/64$. The gate there opens with probability $3/4$, so the new $r_L$ falls by $3/800$. Now $q>2r_L$. The nominal certificate fails.

**Repair.** Use the four-flag threshold with probability $2/9$, otherwise the single-index rule with no miss attempts. The largest gate probability is $2/9+(7/9)/4=5/12$. The expectation of any function in $[0,5/12]$ changes by at most $5\delta/12=1/480$. The nominal rates are $r_L=5/128$ and $r_H=7/48$. Thus $r_L^-=5/128-1/480=71/1920$ and $r_H^+=7/48+1/480=71/480$. Choose $q=71/960$. Both extreme confirmation ratios are exactly two in opposite directions and all refusal masses exceed $1/2$. This gives at least $71/1280=5.546875\%$.

**Strong comparator.** An adversary can move mass $\delta$ from eligible to ineligible within $X_j=1$ in L, in proportion to the source cells. In H move the same amount in the opposite direction. Source masses $1/8$ and $1/16$ suffice. These are separate tests of the same $q_j$. Both changes have magnitude $2\delta T_j$ since the source has the uniform conditional law on that half of the words. Combining the guards yields
$$
14(T_j+F_j)+32\delta T_j\le4(4T_j+F_j-32\delta T_j),
\qquad F_j\le(1-80\delta)T_j/5.
$$
This necessity holds for any encoder. At $\delta=1/200$, $F\le3T/25$ and $T-F\le1/2$ give $T\le25/44$ for a raw bit. Averaging the shifted low rates gives a worst-index utility at most $3[(4-32\delta)T+F]/(32n)\le27/512$. The raw rule with miss probability $1/22$ and $q=9/128$ attains this bound. Its gate maximum is $1/4+(3/4)(1/22)=25/88$. Thus the repaired summary beats the optimal raw bit by **at least 0.2734 percentage points**. The summary lower bound has no matching optimality proof under TV uncertainty. For $\delta>1/80$ the same inequality forces silence even with full recall, using a smaller nested radius if needed.

## Two requests

**Why one bit helps twice, but gains less than one percentage point**

This is a finite synthetic result. The target was set before the calculation. The checker uses exact arithmetic. No optimality claim is made for either displayed policy.

### Experiment

Compare inclusion $R$ and omission $D$ of a designated day. The coach knows provisional reports prepared without the day. The device knows which world it serves. In $R$ it sees four independent fair flags $X$ at expiry. It keeps either one raw coordinate selected **before** observing $X$ or an arbitrary one-bit function. A secret data-independent tape can randomize the entire policy, including the coordinate, across both stages. Its position cannot encode additional data. The bit is read-only. In $D$ any causal reply law common to all scenarios is allowed.

Each new request supplies the index and a fresh eligibility bit. An eligible draft may be confirmed (A) or withheld (W). Otherwise W is compulsory. In $D$ every draft is eligible. No private information about an earlier eligibility survives except through the public history. Fixing the tape therefore leaves a first gate and a continuation gate depending on the message and the observed requests and replies. The gates decide whether to confirm **if** eligible. No future request is known at expiry.

For index $i$, the retained eligibility probability given the word is $p_i=(1+3X_i)/16$ in L and $7/8$ in H. In each scenario use either independent uniform thresholds or one shared uniform threshold. Thus joint eligibility for distinct $i,j$ has probability $p_i p_j$ or $\min(p_i,p_j)$. Use their convex hull. The tape is independent of these thresholds. Past public evidence is neutral. The coach asks $i$ and specifies a different next index after each reply, giving $4\cdot3\cdot3=36$ trees. There is no additional private signal in the choice of query, timing or delivery.

For every path prefix $h$ and next symbol $y$, check in both directions

$$
R(hy)\le2D(hy),\qquad R(hy)D(h)\le2D(hy)R(h).
$$

The first cap forces common support. On unreachable branches use the written inequalities, with no division by zero. The same D law across scenarios makes both tests linear in the retained path law. Hence checking the four corners covers mixtures, even after conditioning. The objective $v$ is the minimum over trees and laws of the **expected fraction of two requests confirmed**, giving each world weight one half. In particular divide the sum of expected counts by four. A mixture of trees chosen independently cannot reduce this guarantee.

### No double confirmation

Under independent thresholds, for each fixed word and tape the AA gates on a particular path are identical across L and H. If open, the ratio of eligibility probabilities is at least $(7/2)^2=49/4$. Thus $49 R_L(AA)\le4 R_H(AA)$. The shared omission law implies $R_H(AA)\le4 R_L(AA)$. Both must vanish. Every word has positive mass and the independent thresholds give positive joint eligibility everywhere. Consequently the AA gates are closed almost surely, also under shared thresholds. This argument permits full recall of the original word. It rules out two confirmations, not a single confirmation after W.

### Attainable policies

In each row, choose a uniform subset $S$ of the indicated size before seeing $X$. Always withhold after A. Let $G_i$ be the first gate and $K_{ij}$ the gate after W. The plain card saves the flag at a uniform index $r$ and opens a gate just when its requested index equals $r$ and the saved value is one.

* **Raw**. Use probability $4/449$ for the extra card and $1/6$ for the retry card. Use plain otherwise. Extra keeps the plain first gate. After W it opens if that gate was closed and either the saved bit is one or $j\ne r$. Retry acts as plain when the bit is one. When zero, it opens first for $i\ne r$ and after W for $i\ne r$ and $j\ne r$.
* **Summary**. Use probability $7/90$ for $|S|=4$, $1/6$ for $|S|=3$, and plain otherwise. For either subset card, save whether at least **two** flags in $S$ are one. Open either gate when the saved bit is one and its requested index belongs to $S$.

For each card and word, the retained masses of AW and WA are $G_i p_i$ and $K_{ij}(p_j-G_i p_{ij})$. Average these masses over words and cards. Denote the L shared masses by $a,l$. Both constructions are exchangeable. Use the same omission masses $d=2a$ for AW and $e=2l(1-d)/(1-a)$ for WA everywhere. These are unconditional masses, so the second gate in D after W opens with probability $e/(1-d)$. WW takes the remainder.

| Policy | $a$ | $l$ | $d$ | $e$ | Achieved score |
|---|---:|---:|---:|---:|---:|
| Raw | 21/512 | 7833/229888 | 21/256 | 1840755/28218752 | 6274485/112875008 |
| Summary | 707/15360 | 1499/46080 | 707/7680 | 10452527/168802560 | 78505997/1350420480 |

The floor function checks all four histories and both first replies for each tree and each law. Shared threshold after an unsuccessful attempt can make a second confirmation especially unlikely in L. The independent H case can still give it appreciable mass. This makes using a simple single-request optimum twice unsafe.

### Global ceiling without assuming an optimal symmetric policy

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

### Certificate format and verification

Each of the 50 data lines in [multipliers.txt](multipliers.txt) supplies 56 nonnegative integer multipliers for one box, raw first. For each of four first indices the five parent rows precede the nine child rows. Multiply the inequalities by these numbers, sum and move every term except the objective to the right. The checker clears denominators with 7000. Bound each residual coefficient of a D mass by its positive part because each mass lies in $[0,1]$. This also handles rounded multipliers safely.

The remaining right side is a constant plus a linear score on $a,b,l,h$. Fix the entire independent tape. A raw encoder is one of four coordinate masks. A general encoder is a partition of the sixteen words into two cells, including empty cells. Swapping the two names leaves the optimal score unchanged, giving 32,768 representatives. For each cell with size $m$, counts $n_i$ of ones and counts $u_{ij}$ of $(0,1)$, the contributions in units of $1/1024$ are

| First gate | $a_i$ | $b_i$ | $l_{ij}$ if second gate opens | $h_{ij}$ if second gate opens |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | $4m+12n_j$ | $56m$ |
| 1 | $4(m+3n_i)$ | $56m$ | $12u_{ij}$ | $7m$ |

Example for an open first gate. Under L shared, $p_j-\min(p_i,p_j)=3/16$ exactly on a 0-to-1 pair and zero otherwise. Each word weighs $1/16$, giving $12/1024$ per such pair. Under H independent the probability is $(7/8)(1/8)$ times the word weight, giving $7/1024$.

For each first gate value maximize the second contribution separately for each successor by taking its positive part. Only then take the better first gate, so it cannot depend on the unknown next request. Sum over first indices and cells and maximize over masks. This bounds every fixed tape and hence their average. The privacy rows are imposed on the average policy, never on each tape separately. Divide by the positive objective coefficient and take the largest box bound.

Multiplier search used a floating-point LP with column generation. A search can start with silence, solve the rows over a lottery of current tables, then add a maximizing mask and gates from the linear score until the bound is satisfactory. Prices can be replaced by any nonnegative integers. The replay only needs a valid upper bound and verifies it directly over the entire policy class. No unverified optimization output enters the conclusion.

### Decision

| Class | Achieved lower bound | Certified global upper bound |
|---|---:|---:|
| Raw | 6274485/112875008 | 12007121/213332992 |
| Summary | 78505997/1350420480 | 79021915/1279997952 |

Subtract raw upper from summary lower and raw lower from summary upper. The optimal gain lies strictly between **0.18 and 0.62 percentage points**. The pre-existing one-point hypothesis is false in this benchmark. Neither arm's exact optimum is claimed. Changing the retention model, fresh input, scenario family, seed access, retry rule or timing can change the answer.

### What the bounds let the owner decide

For any service floor strictly above the raw ceiling and at most the summary floor, including 5.7%, no raw bit can meet it. Zero bits cannot outperform a raw bit. Two raw flags suffice. Choose a uniform pair and serve only the first request. For a selected coordinate open on a one. For an unselected coordinate open with probability $1/4$. The gate probabilities conditional on a one or zero are $1/2+(1/2)(1/4)=5/8$ and $(1/2)(1/4)=1/8$. Thus first confirmation masses are $21/256$ in L and $21/64$ in H. Set D to $21/128$. After the first reply, withhold deterministically. All guards pass and the worst fraction is $(21/256+21/128)/4=63/1024$. The minimum memory in that interval is exactly one coded bit or two preselected raw flags. The guarantee is averaged across deadlines. A service that must handle the second request at a positive rate has a different constraint.
