<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# How much detail can my health twin safely share?

A coach sees an average of six to eight hours of sleep and asks, “Was it at least seven?” Even with dates hidden, the reply could reveal whether Thursday contributed to that average. This synthetic demo lets the owner check what the reply reveals, what a safer rule costs and how much better any safe rule in a specified family could do.

## Try the owner audit first

From this directory use Python 3.10+ with its standard library.

~~~sh
python3 -I -S owner_audit.py
~~~

**Is it safe?** The original rule confirms whenever true. It passes under each recipient model separately. With equal model weights, the first report multiplies inclusion odds by 2/3 and the second by 20/9, above the limit of two. Checking only the full exchange (40/27) would miss this. The checker verifies the repair for every mixture of the two declared scenarios.

**How much detail does the repair cost?** With the first rule fixed, the score is the chance of sending the narrower range over all exchanges, weighting both worlds and both scenarios equally.

| Sleep demo | Exact probability | Rounded rate |
|---|---:|---:|
| Original rule, unsafe | 67/864 | 7.75463% |
| Verified repair | 25513/350496 | 7.27911% |
| Upper bound for any safe choice of the two rates | 5607/77024 | 7.27955% |

The repair costs about **0.47552 percentage points**. The first row exceeds the ceiling because the original rule violates the privacy condition. The repair preserves **93.87% (about 94%) of the opportunities to confirm truthfully** in this example. This is the repaired rate divided by the original rate, exactly 76539/81539. The overall confirmation rate is 7.27911%. Neither percentage measures a reduction in privacy risk or predicts performance with real users.

**Could another safe rule do better?** By at most 115/26363871 in probability, or about **0.0004362 percentage points**. The checker subtracts the exact fractions before rounding. Scaling that bound to a million exchanges gives about 4.362 additional confirmations in expectation, fewer than five. No million-trial experiment was run. This applies only to two adjustable rates after a fixed first rule. The six proposed multistage tasks below use a different score.

To inspect the owner's certificate separately, run

~~~sh
python3 -I -S owner_audit.py issue > receipt.json
python3 -I -S owner_audit.py verify receipt.json
~~~

The repair sends a narrow range when eligible with probabilities 1092/1217 and 1 in the inclusion and omission worlds respectively. The default run also rejects six altered certificates, shows how a secret coin toss between safe plans can yield a factor of 40/19 and measures the cost of widening the assumptions in a separate one-report example. The JSON is for the owner's private inspection.

[Walkthrough and proof](AUDIT.md) · [Receipt checker](owner_audit.py) · [Pair test](scenario_edges.py) · [Transcript arithmetic](knowledge_region.py) · [Lean lemmas](ScenarioEdges.lean)

The verifier reads a fixed model, never a person's records. Its prior assumptions are visible. It cannot certify what a real coach already knows or undo an earlier disclosure. The demo supplies a feasible policy and a tight analytic bound for one two-rate repair. Joint design over multiple reports is an open problem.

## Replay all results

On a POSIX machine use Python 3.10+ (reference CPython 3.10.1), [elan](https://lean-lang.org/install/) and Lean 4.17.0. Install the pinned toolchain once with `elan toolchain install leanprover/lean4:v4.17.0`. From this directory run

~~~sh
sh reproduce.sh
~~~

The offline replay uses Python's standard library with user sites disabled and Lean's bundled Std. It needs no package installation at runtime, data download, model, solver, credentials or paid service. A successful run ends with “Owner audit, memory checks and three Lean files passed.” Any failed check exits nonzero.

## What happens across several measurements?

Run `python3 -I -S sharing_cases.py` for the six [synthetic sizing cases](sharing_cases.py). A coach requests a sleep range, a step range and, in longer cases, a heart rate variability range. A shared uniform rank links the metrics with probability 0, 1/2 or 3/4. Each report earns zero for withholding, one for a broad interval and two for a true refinement. Divide by the maximum score. The two paired recipient models give broad and fine counts out of 20 for each slot.

Each row prints horizon, dependence, signed guard count, feasible score, truth ceiling ignoring privacy, the first failure of maximum precision and elapsed seconds. Reporting full precision only in slot one is safe in all six cases. Maximum precision throughout fails a cumulative check at broad then fine. These tasks have different laws from the sleep walkthrough above. The open problem is to certify how closely a jointly repaired plan approaches the optimum.

## Additional application — is permission to remember worth granting?

A coach asks to validate two of four drafts. Only one data-dependent bit may persist between provisional checks and later requests. A private random seed independent of the data is allowed. The second request may depend on the first reply. The original prediction of at least one percentage point of improvement is refuted.

| Requests | Best raw bit | Best derived bit (raw allowed) |
|---|---:|---:|
| One | 6.1523% | 8.2031% |
| Two | 5.5588% to 5.6283% | 5.8134% to 6.1736% |

Decimals are rounded for display. One request has a matching proof of optimality. Two requests have separate achievable and upper certificates. The score is a worst-case expected fraction of confirmations with equal weight on including and omitting the day. The gain for two lies strictly between 0.18 and 0.62 percentage points. For example, a hypothetical 5.7% service target separates the two permissions. This illustration was chosen after computing the bounds.

### What is protected in the memory comparison?

A specific day's inclusion in the computation. A reply is a truthful confirmation or a visible withholding. For each declared recipient scenario, both the complete prefix and the latest reply given that prefix change inclusion odds by at most a factor of two in either direction. The two-request result starts with neutral evidence. The test assumes a restricted device interface, a common omission policy and no other disclosures. It does not show that an actual recipient fits either model, that the stored bit is harmless or that old records were erased. No participant records or medical recommendations are included.

### What is checked in that comparison?

- [One request](ONE_REQUEST.md) and [Python](late_choice.py) give the one-bit optimum, a history cutoff and a distribution-shift check. Try `python3 -I -S late_choice.py --history 21/20 --target 7/100`.
- [Two requests](PROOF.md) explains the 36 trees, four corner laws, feasible policies and global bounds. [Python checker](two_requests.py) derives bounds from [integer multipliers](prices.txt) and enumerates every distinct binary partition up to relabeling. Only the comparison of exact fractions determines the result.
- [LateChoice.lean](LateChoice.lean) checks selected one-request bounds, the four-flag mask calculation and the no-double-confirmation implication. [TwoRequests.lean](TwoRequests.lean) proves arithmetic for the two linear cuts and the final implication given rounded bounds. Lean does not verify the entire probabilistic reduction, the certificate parser or Python's enumerations.

## Attribution and licence

Zastava Research, 2026. Python, Lean and shell sources are [MIT](LICENSE). The documentation and benchmark certificate are [CC BY 4.0](CC-BY-4.0.txt). Synthetic cases are specified in the documentation. Software and writing were prepared with AI assistance, including OpenAI Codex. The linked mathematical arguments and exact replay are provided for independent review.
