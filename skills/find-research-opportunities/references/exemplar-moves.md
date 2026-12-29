# Moves from papers that challenged an accepted result

Use this after you have a candidate assumption in empirical AI, NLP or data mining and need a test that could separate it from its rival. Pick the one move that fits the doubt. The published cases show how a move worked and where it was weak. They are never evidence that the user's own topic is open.

The papers did not present themselves as applying Alvesson and Sandberg's method. Naming their moves is our reading. Page numbers are printed pages unless an arXiv version is named.

## Name the kind of challenge

- **Measurement.** The number is real but does not support the conclusion. Targets: the metric, a shortcut in the data, a weak baseline, leakage or a broken benchmark, or the step from an offline score to a decision.
- **Conceptual.** People use one word for different things, or ask the question of the wrong object. A new definition counts only if some test comes out differently under it.

## Five moves

| Doubt | Move | Rival to rule out | Do not use when |
|---|---|---|---|
| The model scores well for another reason | Remove an input the task definition requires. If the score survives, check that strong models use the same shortcut. | The cases that remain hard are simply harder, for people too | The removed input is helpful but not required |
| The benchmark cannot tell methods apart | Define "trivial" before looking, then solve the benchmark with the weakest tool that fits the definition | The trivial rule works because it was tuned on test labels | You would have to tune on test labels without saying so |
| The gain comes from something bundled with the new method | Give the bundled advantage to a very simple baseline. Then list every other difference left between the two sides and separate each one. | One of the differences you left in place | The simple baseline enjoys an undisclosed advantage of its own |
| A method is judged useless | Accept the part that holds, then ask where the method is misapplied | The repaired version wins because of a second change | The repair was not tested alone |
| A key word carries two meanings | Write the properties the word must have, and ask which belong to the definition and which the critic added | The property varies as much when only the random seed changes | No test would come out differently under the new definition |

The strongest form of any move is a case where the two explanations predict **opposite** results, plus a check that the case itself is fair, such as human accuracy or a seed-variation baseline.

## What the cases show

**Required input removed.** [Gururangan et al. (2018)](https://aclanthology.org/N18-2017.pdf) gave a classifier only the hypothesis. It reached 67.0% on SNLI against a 34.3% majority baseline (Table 2, p. 108). They then split the test set into easy and hard items to see whether strong models relied on the same cues (Table 5, p. 110). [Poliak et al. (2018)](https://aclanthology.org/S18-2023.pdf) ran the idea on ten datasets, and it beat the majority baseline on six (Table 2, p. 184). [McCoy et al. (2019)](https://aclanthology.org/P19-1334.pdf) stated three shortcuts in advance and built sentences on which each one fails. Models were mostly below 10% there, with chance at 50% (p. 3431). People reached 76% to 97% (pp. 3433-3434), so difficulty alone is a poor rival.

**Trivial solution.** [Wu and Keogh, arXiv version](https://arxiv.org/pdf/2009.13807) define trivial as solvable with one line of basic MATLAB (p. 2) and solve 316 of 367 Yahoo series (Table 1, p. 4). The parameters were found per series, so this shows a simple signal and not the accuracy of a blind detector. That last clause is our inference. [TSB-AD (2024)](https://proceedings.neurips.cc/paper_files/paper/2024/file/c3f3c690b7a99fba16d0efd35cb83b2c-Paper-Datasets_and_Benchmarks_Track.pdf) disputes that being easy is by itself a reason to drop a dataset (p. 2).

**Bundled advantage, then repair.** [Zeng et al., arXiv v3](https://arxiv.org/pdf/2205.13504) gave direct multi-step forecasting to a linear model, which beat the Transformers on nine datasets (Table 2, p. 5). Two differences stayed: a longer input window, reported in the appendix (p. 9), and no mixing across variables (p. 4). [PatchTST](https://arxiv.org/pdf/2211.14730) answered with a Transformer that also keeps variables separate. In its ablation on Traffic, that change alone accounts for most of the gain (Table 7, p. 9). Look for the second difference before crediting the first.

**Contested word.** [Jain and Wallace (2019)](https://aclanthology.org/N19-1357.pdf) list two properties attention should have if it explains predictions (p. 3543) and find neither consistently. [Wiegreffe and Pinter (2019)](https://aclanthology.org/D19-1002.pdf) accept the correlation result (p. 13), dispute that an explanation must be unique, and add a uniform-weights baseline and a seed-variation baseline (p. 15). They conclude that the answer depends on the definition (p. 19). They do not claim that attention is a faithful explanation.

## Write it into the opportunity

Add these to the existing entry. Keep each to one sentence.

- **Move:** which one, and why its condition holds here
- **Rival explanation:** what else would give the same result
- **Separating case:** the observation on which the two disagree, and which way each predicts
- **Differences left:** what still varies between the two sides after the comparison

If no separating case can be built with the data the user can obtain, say so and mark the opportunity weak.
