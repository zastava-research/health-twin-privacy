<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# What should one bit remember before the next request is known?

**Decision.** A twin has compared several provisional reports with and without a designated day's data. The owner will close access to the comparison results today. Only tomorrow will a coach request one final check. Can a single derived bit support more truthful confirmations than any one of the original bits? In the synthetic family below the answer is yes. A second finding gives a point at which even keeping all the results buys nothing.

## Try an owner decision

Run from the repository root. The optional target of 7% illustrates the calculation.

~~~sh
python3 -I late_choice.py --history 1 --target 7/100
python3 -I late_choice.py --history 21/20 --target 7/100
python3 -I late_choice.py --history 107/100 --target 7/100
~~~

The first case passes with a summary bit. The second needs full recall among the listed choices. The third cannot support a positive rate. Two- and three-bit summaries are outside the comparison. The script orders raw before derived when both pass for convenience. They use the same persistent bit count and need not be equally sensitive. The history factor is model input, not a measured attribute of a person. The command without arguments also runs the TV stress test.

## What changes at the retention deadline

The earlier theorem concerns whether one specified path can have **any** positive mass. Its private construction already admits a streaming implementation for that path under its shared-past assumption. Sample the target word on a data-independent tape, then keep one bit saying whether every flag so far matches the target. An arbitrarily small probability qualifies. This observation motivates asking for a useful rate when the *choice* of the later task is unknown.

For a **single known follow-up**, a stronger reduction applies. Freeze a public history, draw fresh coins, and suppose an encoder sees the entire earlier word $X$ at expiry. Later it receives only an eligibility bit $E$ and may confirm only if $E=1$. For any full-memory policy, compute $g(x)$, its chance of confirming on input $(x,1)$, averaging over its coins. Save a Bernoulli bit of mean $g(x)$. Confirm if the stored bit and $E$ are both one. The conditional output law is identical on every input, so it preserves utility, refusals and both privacy checks for every scenario, including unequal earlier distributions. The deletion device can retain its original answer law. This charges persistent data-dependent state across the cutoff. It does not bound temporary computation before expiry. Additional private inputs at query time or several subsequent uses require a new analysis.

## Threat model and workload

- The protected fact is whether a designated day was included in the computation ($R$) or omitted ($D$). Permission to keep a summary is a separate choice made before seeing $X$. The coach sees the draft, previous releases, request identity, deadline, confirmation and withholding. The guarantee concerns disclosure to that coach. The stored bit itself may be sensitive.
- At a registered public prefix $h$, $X$ is a vector of $n\ge4$ earlier private checks. They could concern provisional sleep, steps, active minutes and distance bins. After expiry the controller gets one index $j$ and one fresh binary comparison $E_j$ from a restricted computation. That computation checks whether the chosen finalized bin agrees with its draft prepared without the day. Under $D$ it always agrees. Access to old inputs, an extra cached value, or a fresh comparison that encodes more than this bit changes the model. The restriction is an interface assumption, not a proof of physical erasure.
- One request is made independently of hidden data and coins given $h$. The receiver can choose any index. All indices must pass, and the score is the **minimum over indices and scenarios** of the mean of the two worlds' confirmation probabilities, conditional on reaching $h$. Equal world weights define a utility preference. A draft must still need validation. We study a single follow-up, with no second attempt.
- A hidden random seed independent of the data and scenario may be shared across the cutoff. For a fixed seed the encoder writes one bit and the decoder has two possible sets of indices on which it attempts confirmation if eligible. The raw-bit comparator chooses its index using the seed before seeing $X$, then may use any decoder. A data-dependent stored index would itself carry information. Every class has a common deletion rule per index. The earlier public transcript is fixed, and the new seed is fresh given that transcript.
- Two synthetic recipient scenarios, L and H, share independent fair earlier bits conditional on $h$ under retention. Given $X$, the retained chance of $E_j=1$ is $1/4$ if $X_j=1$ and $1/16$ otherwise in L, and $7/8$ everywhere in H. No joint law of future comparisons is needed for one request. These values make the bounds calculable. They are **not fitted wearable frequencies**.
- The previous transcript has likelihood ratio $\ell=P_R(h)/P_D(h)$ equal to $1/g$ in L and $g$ in H, with $1\le g\le2$. This describes evidence already released by the twin. A recipient's external prior odds are separate. One valid prefix has $P_D(h)=1/3$ and $P_R(h)=\ell/3$, with a constant final refusal on the other branch. Both first-step outcomes pass both caps. At $h$, for each reply with conditional probabilities $r,d$ impose $d/2\le r\le2d$ and $d/2\le\ell r\le2d$. Apply the same checks to $1-r,1-d$. With a fixed deleted law, arbitrary mixtures of the two full scenarios pass by summing joint inequalities and averaging conditional ones with the updated weights.

## Exact frontier for every menu size of at least four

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

### Why every one-bit encoder satisfies the bound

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

### Numerical interpretation and sensitivity

| Earlier evidence $g$, four possible requests | No bit | Best raw bit | Best one-bit summary | All four |
|---|---:|---:|---:|---:|
| 1 | 0% | 6.1523% | 8.2031% | 19.6875% |
| 1.05 | 0% | 4.8336% | 5.0986% | 18.3790% |
| 1.07 | 0% | 0% | 0% | 0% |

At $g=1$, the summary wins by **2.0508 percentage points** over the best raw bit. Both rates decay as $1/n$. At the cutoff $\alpha=0$, so the one-bit policies tie at a positive rate before both become silent. Increasing $g$ changes the previous disclosure in the model. The cutoff is specific to these opposing likelihood ratios and scenario probabilities.

## Stress test with uncertainty in all joint cells

Set $g=1,n=4$. For each index and scenario allow a total variation ball of radius $\delta=1/200$ around the joint law of $(X,E_j)$. This allows changes in earlier marginals and correlations. Evaluate the worst index and scenario, including all shifts. The seed remains independent. The balls are stress tests, with no claim of population coverage.

The nominal optimum has $r_L=7/128$, $q=7/64$. Moving $1/200$ from $(1111,1)$ to $(1111,0)$ in L is feasible since the source has probability $1/64$. The gate there opens with probability $3/4$, so the new $r_L$ falls by $3/800$. Now $q>2r_L$. The nominal certificate fails.

**Repair.** Use the four-flag threshold with probability $2/9$, otherwise the single-index rule with no miss attempts. The largest gate probability is $2/9+(7/9)/4=5/12$. The expectation of any function in $[0,5/12]$ changes by at most $5\delta/12=1/480$. The nominal rates are $r_L=5/128$ and $r_H=7/48$. Thus $r_L^-=5/128-1/480=71/1920$ and $r_H^+=7/48+1/480=71/480$. Choose $q=71/960$. Both extreme confirmation ratios are exactly two in opposite directions and all refusal masses exceed $1/2$. This gives at least $71/1280=5.546875\%$.

**Strong comparator.** An adversary can move mass $\delta$ from eligible to ineligible within $X_j=1$ in L, in proportion to the source cells. In H move the same amount in the opposite direction. Source masses $1/8$ and $1/16$ suffice. These are separate tests of the same $q_j$. Both changes have magnitude $2\delta T_j$ since the source has the uniform conditional law on that half of the words. Combining the guards yields
$$
14(T_j+F_j)+32\delta T_j\le4(4T_j+F_j-32\delta T_j),
\qquad F_j\le(1-80\delta)T_j/5.
$$
This necessity holds for any encoder. At $\delta=1/200$, $F\le3T/25$ and $T-F\le1/2$ give $T\le25/44$ for a raw bit. Averaging the shifted low rates gives a worst-index utility at most $3[(4-32\delta)T+F]/(32n)\le27/512$. The raw rule with miss probability $1/22$ and $q=9/128$ attains this bound. Its gate maximum is $1/4+(3/4)(1/22)=25/88$. Thus the repaired summary beats the optimal raw bit by **at least 0.2734 percentage points**. The summary lower bound has no matching optimality proof under TV uncertainty. For $\delta>1/80$ the same inequality forces silence even with full recall, using a smaller nested radius if needed.
