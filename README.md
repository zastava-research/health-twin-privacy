<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# How much detail can my health twin safely share?

**A health twin can pass a privacy check for the whole conversation while breaking the same limit in a single reply.**

A coach asks about sleep duration and gets a clue about whether Thursday counted in the average. Our [local checker](owner_audit.py) identifies the leak in a synthetic sleep example, verifies a repair and bounds how much useful detail the owner could recover.

## Key results

| Sleep audit | Result |
|---|---:|
| Allowed change in inclusion odds | ½× to 2× |
| Whole exchange under the original rule | **1.48× · Pass** |
| Second reply given the first | **2.22× · Fail** |
| Truthful confirmations preserved after repair | **93.87%** |
| Gap to the certified upper bound (with the first rule fixed) | **< 0.00044 percentage points** |
| Altered certificates rejected | **6 of 6** |

## Quick start

Run from the repository root with Python 3.10+ and its standard library.

~~~sh
python3 -I -S owner_audit.py
~~~

The sleep demo produces a **334-byte certificate**. It identifies the mixture that exposes the leak, specifies the repaired rule and provides evidence for an upper bound on how often the twin can safely confirm that average sleep reached seven hours. The owner can verify all three offline using the local model and exact arithmetic, without running an optimizer.

You can [issue and verify the certificate in separate processes](docs/AUDIT.md#checking-the-results-locally).

## How one reply gives away a clue

The owner wants sleep advice without revealing which nights counted. The twin reports a nightly average of at least six but under eight hours. The coach asks, “Was it at least seven?” The twin says “yes” whenever true and otherwise declines.

![Estimated probability that Thursday counted goes from 50% to 40% to 59.7%, above the reply ceiling of 57.1% but below the cumulative ceiling of 66.7%.](docs/sleep-inclusion.svg)

The first report makes inclusion look less likely. That downward move masks how much the next “yes” reveals. Under either model of the coach’s prior knowledge alone, “yes” exactly doubles the odds that Thursday counted. With equal initial weights, the first report changes the balance between models differently depending on whether Thursday counted. [See the conditional probabilities](docs/AUDIT.md#from-two-safe-models-to-an-unsafe-reply).

## What the checker proves

- **Privacy.** For a fixed plan, any violation in the declared mixture family has a witness involving at most two models. The [pair test](src/scenario_edges.py) verifies the repair for every mixture using exact arithmetic.
- **Cost.** Keeping the first rule fixed, the twin withholds about one in ten eligible confirmations when Thursday counts. When Thursday is omitted, it confirms whenever possible. Averaged equally across models and inclusion choices, the confirmation rate falls from 7.75463% to 7.27911%.
- **Remaining improvement.** The [certified ceiling](docs/AUDIT.md#repair-and-a-checkable-upper-bound) is about 7.27955%. Adjusting those two confirmation probabilities could add fewer than five confirmations per million exchanges in expectation.

## Planning several reports

~~~sh
python3 -I -S benchmarks/sharing_cases.py
~~~

The [six benchmarks](benchmarks/sharing_cases.py) cover sleep and steps, with three adding heart rate variability. A narrow range earns two points, a broad range one and a refusal zero. Scores are expected percentages of available points.

In all six cases, maximum precision breaches the cumulative limit by the second report. Answering only the first is safe. For two reports it scores **24.69%**, against **49.38%** without privacy constraints. [These bounds](docs/AUDIT.md#reading-the-six-benchmark-rows) leave the safe optimum open. Could sharing less about sleep allow more detail about steps?

## Reproduce all results

With Python 3.10+ and [elan](https://lean-lang.org/install/) on a POSIX system, install Lean once and run the offline checks.

~~~sh
elan toolchain install leanprover/lean4:v4.17.0
sh reproduce.sh
~~~

Success ends with `Owner audit, memory checks and three Lean files passed.` [ScenarioEdges.lean](proofs/ScenarioEdges.lean) checks selected mathematical steps. The Python implementation remains outside Lean.

## Further experiments

[One-bit memory](experiments/memory/README.md) asks what the twin should remember before a coach chooses a question. It uses a separate workload and score.

## Limits and licence

The guarantee depends on the declared models. It cannot establish what a real coach knows, verify message delivery or undo earlier disclosures.

Zastava Research, 2026. [MIT](LICENSE) for Python, shell and Lean. [CC BY 4.0](CC-BY-4.0.txt) for documentation, figure and certificate data. Code and writing were prepared with AI assistance, including OpenAI Codex.
