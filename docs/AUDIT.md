<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Can my twin narrow a sleep range?

A coach already sees that mean sleep falls in the interval from six hours up to, but excluding, eight. A second report would narrow it to seven to eight hours. Could this new detail more than double the coach's odds that Thursday contributed to the mean? The checker runs **before** sending. It tests the whole reply rule, including the choice to withhold.

## A fully specified synthetic experiment

Let R use four nights and D omit Thursday. The mean is 350, 390 or 430 minutes. Each pair of possible means is arithmetically consistent with three unchanged nights and a fourth duration of 4R − 3D minutes. No independence or biometric realism is inferred. The distribution in each world conditional on a recipient scenario is specified below. The sender knows the world and the mean, but cannot see the scenario.

| Scenario | R broad | R eligible for fine | D broad | D eligible for fine |
|---|---:|---:|---:|---:|
| 0 | 1/3 | 5/108 | 3/5 | 1/24 |
| 1 | 1/3 | 5/36 | 2/5 | 1/12 |

Broad means [360,480) minutes and fine means [420,480). Entries for fine are unconditional masses within a world and scenario. For each column pair b,f the three state probabilities are (1−b,b−f,f). A single unknown weight t in [0,1] mixes scenarios 0 and 1 in proportions 1−t,t throughout both worlds and both rounds. Outside evidence can change the starting odds. Here both roots have mass one.

Round one reports broad whenever true and otherwise stops visibly. Round two reports fine with probability x in R or y in D when eligible. All other continuations say hold. The three observable transcripts are stop, broad followed by hold, and broad followed by fine. Only these labels leave the device. Any variation in timing or wording carrying additional evidence changes the experiment.

## Why the first test fails

Write R(h) and D(h) for the probabilities of observing a public prefix h in each world. Bayes' rule multiplies the initial odds by R(h)/D(h). For every extension c of h, require both

- R(c) ≤ 2 D(c) and the reverse, for the entire history
- R(c) D(h) ≤ 2 D(c) R(h) and the reverse, for the new reply given h.

The cumulative tests catch one-sided support. Histories impossible under both worlds contribute no evidence. The two bounds answer different questions.

Initially x = y = 1. Both endpoints pass. At t = 1/2, R(broad) = 1/3 and D(broad) = 1/2. For the complete fine path the masses are 5/54 and 1/16. Their ratio is 40/27. But after broad the conditional fine probabilities are 5/18 and 1/8. Their ratio is **20/9**. The first reply had moved the odds in the other direction by 2/3. Multiplication gives (2/3)(20/9) = 40/27. The second answer fails the incremental cap even though the cumulative cap holds.

## From two safe models to an unsafe reply

The first report tells the coach that the average was at least six but under eight hours. The coach asks, “Was it at least seven?” Under the original rule the twin answers “yes” whenever it can. For each model, divide the fine mass by the broad mass in the same world to get the conditional probability of “yes”.

| Initial model | Thursday omitted (D) | Thursday included (R) | Factor on inclusion odds |
|---|---:|---:|---:|
| A (scenario 0) | 5/72 ≈ 6.94% | 5/36 ≈ 13.89% | 2 |
| B (scenario 1) | 5/24 ≈ 20.83% | 5/12 ≈ 41.67% | 2 |
| Equal initial weights | 1/8 = 12.50% | 5/18 ≈ 27.78% | 20/9 ≈ 2.22 |

Mix the **joint** probabilities before conditioning. With Thursday included, the broad report is equally likely in A and B. With Thursday omitted, it occurs with probability 3/5 in A versus 2/5 in B. After the report, A therefore carries half the weight in R but three fifths in D. This shifts D toward the model where “yes” is rarer.

The [figure in the overview](sleep-inclusion.svg) uses two separate assumptions. The two models start with equal weights, and the coach initially assigns a 50% chance to Thursday's inclusion. The first reply takes the odds from 1 to 2/3, a probability of 40%. The second takes the odds to 40/27, a probability of 40/67 ≈ 59.7%. A twofold increase from the starting odds would allow 2/3 ≈ 66.7% probability. From the odds just before “yes”, the corresponding ceiling is 4/7 ≈ 57.1%. Only the latter is exceeded.

## Why finitely many checks cover a continuum

For any finite list of paired laws mixed with common weights, transcript masses are affine in the weights for a fixed policy. Suppose R(c)D(h) > B D(c)R(h). Then both parents have positive mass. Set k = D(c)/D(h) at this witness. On the slice D(c)−kD(h) = 0 maximize the linear expression R(c)−BkR(h). A vertex of this simplex slice uses at most two generators because normalization and the slice impose at most two independent equalities. A positive maximum gives a violation there. If D(h) vanishes there, the cumulative parent test already fails because R(h) is positive. Exchange R and D for the other direction. Cumulative tests alone are affine here.

On any pair the signed difference is a(1−t)² + mt(1−t) + ct². It is nonpositive exactly when a,c ≤ 0 and either m ≤ 0 or m² ≤ 4ac. For m positive this follows by completing the square in t/(1−t), with zero endpoint coefficients handled by the limit. The producer locates a positive residual by maximizing the quadratic. The verifier checks the signs on every pair and substitutes the proposed witness. Its cost after computing masses is O(NV²) arithmetic operations for N explicit prefixes and V generators. Tree size and rational bit lengths still matter.

## Repair and a checkable upper bound

Keep the first reporting rule fixed. The target is the unconditional probability of sending fine, averaged equally over worlds and generators. This is **one utility choice**. It equals (5/108)x + y/32. Every guard must hold over the full continuum even though the score uses an average.

- The original rule x = y = 1 scores 5/108 + 1/32 = 67/864 (7.75463%). It fails the next-reply test above.
- The feasible repair x = 1092/1217, y = 1 scores 25513/350496. The checker verifies every prefix and its complement branches. Keeping only broad by setting x = y = 0 also passes, with zero refinements.
- This repair costs 67/864 − 25513/350496 = 625/131436 in probability, about 0.47552 percentage points.
- Given eligibility, the twin withholds with probability 125/1217 (about one in ten) in R and zero in D. The original rule confirmed every eligible case. Under the same equal weighting, the fraction of truthful opportunities retained is (25513/350496)/(67/864) = 76539/81539 ≈ 93.87%. This conditional fraction has a different denominator from the overall 7.27911% rate. The synthetic eligibility frequencies do not describe an actual coach.
- Before thinning, the conditional fine ratio at t is u(t) = 2 + 4t(1−t)/(3(1+t)). Any feasible rates have x u(t) ≤ 2y. At t = 13/32 this yields x ≤ (2160/2407)y. Since y ≤ 1 and both score coefficients are positive, the optimum is at most 5607/77024.
- The upper bound minus the achieved score is 115/26363871, about 0.0004362 percentage points. Multiplying that difference by 1,000,000 gives about 4.362. Thus any safe improvement in this two-rate family is worth fewer than five additional confirmations per million exchanges in expectation. This is a change of units, with no sampling. The rational challenge need not locate the exact worst odds.

When parent masses are fixed, the edge coefficients are affine in terminal flows. For A = −a, C = −c the test is equivalent to A,C ≥ 0 and existence of s ≥ max(0,m) with s² ≤ 4AC. This is a rotated second-order cone after rescaling. With both parents and descendants variable, products remain.

A separate replay demonstrates why this matters. Two policies each give broad with probability 1/5 in R, and respectively 1/10 and 2/5 in D. Conditional on broad they refine at rates 3/4 and 1/20 respectively in either world. Each passes. A hidden fair choice between them yields conditional rates 2/5 and 19/100, a ratio of **40/19**. The observer learns something about the choice from the first report.

## What does a wider assumption cost?

A separate one-report check measures sensitivity. A recipient knows whether one sensor matches a public reference. Let p be the probability that the other matches when Thursday is included. Only the other match can earn credit. The twin confirms that fact with probability t when true under inclusion and never when false. Under omission the reference always matches and the twin confirms with probability q independent of the scenario. The recipient sees confirmation or withholding.

For an odds cap B ≥ 1 and the original rule t = 1, q = 1/2, both outcomes in both directions pass exactly when 1/(2B) ≤ p ≤ 1−1/(2B). At B = 2 this gives [1/4,3/4]. Fix the scoring distribution at p = 1/2 with equal world weights throughout. The original rule scores (t + 2q)/4 = 1/2 and reaches the ceiling since q ≤ t/2 at p = 1/4.

Now allow p as low as 1/5 while keeping the upper endpoint 3/4. The confirmation guard at 1/5 gives 5q ≤ 2t. The withholding guard at 3/4 gives 3t−2q ≤ 2. Multiply the first rearranged inequality by 8 and the second by 9 to get 11t+22q ≤ 18. The rates t = 10/11, q = 4/11 attain this bound. Checking both endpoints suffices because the guards here are affine in p. The best score falls to 9/22, a **loss of 1/11 or 9.09 percentage points** within this named-only family. This comparison changes the constraint set while holding evaluation fixed. It is a model calculation, separate from the sleep receipt and any participant averages.

## Trust boundary

The receipt binds a local model identifier, witness, candidate rates, challenge and exact scores. The verifier reconstructs the tree from its own fixed specification. The hash identifies the model. It does not authenticate the producer. Other valid certificates can pass. The demonstration checks six specified mutations, not every possible alteration. It assumes trusted local code and does not attest execution, delivery, the recipient's actual belief or storage security. A change of question, knowledge or visible history needs a fresh audit.

[ScenarioEdges.lean](../proofs/ScenarioEdges.lean) checks integer lemmas including the balanced slice, quadratic sign criterion, rotated cone and selected event bounds. The probabilistic reduction, Python code, receipt handling and benchmark assumptions remain outside Lean. The finite-support argument has a classical precedent in [Pinelis, Corollary 4](https://arxiv.org/abs/1204.0249). See also [Pufferfish verification](https://arxiv.org/abs/2008.01704) and [robust channel design](https://www.mdpi.com/1099-4300/26/3/233).

## Checking the results locally

From the repository root, issue and verify a receipt in separate processes with Python 3.10+.

~~~sh
python3 -I -S owner_audit.py issue > receipt.json
python3 -I -S owner_audit.py verify receipt.json
~~~

Keep the receipt local. The [checker](../owner_audit.py) recomputes the feasibility tests and utility bound from the model. The [transcript arithmetic](../src/knowledge_region.py) builds prefix masses and the [pair test](../src/scenario_edges.py) checks the continuous set of mixtures.

## Reading the six benchmark rows

Run `python3 -I -S benchmarks/sharing_cases.py` from the repository root. The [benchmark generator](../benchmarks/sharing_cases.py) specifies broad and nested fine counts out of 20 for each metric, world and model. The first two metrics are sleep and steps. The third, when present, is heart rate variability. With probability 0, 1/2 or 3/4 the metrics use a common uniform rank. Otherwise their ranks are independent. The initial weights of the paired models stay fixed throughout the exchange.

The output columns give the number of reports, dependence probability, signed guard count, first-only score, ceiling ignoring privacy, the first failure under maximum precision and elapsed seconds. In all six rows the first failure is cumulative at a broad report followed by a fine report. This differs from the sleep example, where only the conditional test fails on that path.

A fine report earns two points, a broad report one and a refusal zero. If the broad count is b and the fine count is f, the expected score at full precision is (b + f)/20 points for that metric. Average equally over both models and both worlds, then divide the total by twice the number of reports.

| Reports | Signed guards | Answer only the first | Ceiling ignoring privacy |
|---|---:|---:|---:|
| Two | 48 | 79/320 ≈ 24.69% | 79/160 ≈ 49.38% |
| Three | 156 | 79/480 ≈ 16.46% | 39/80 = 48.75% |

The marginal distributions are the same at all three dependence levels. These scores bound the safe optimum. The gap between them does not establish how much a jointly designed plan could improve the first-only score.
