# Finding a research opportunity in empirical AI

Use this when the argument depends on what a model learns, what an evaluation measures or what a computational proxy represents. A management paper using NLP can have both a measurement problem and a substantive theory question. Identify which one the researcher wants to answer.

## Read the nearest test first

Write down the precise conclusion a reader might rely on. For each of the nearest one or two studies, record as much as the evidence permits.

| Compare | Record |
|---|---|
| Claim | What changes relative to what, for whom, under which conditions? Is the claim predictive, causal, descriptive or about a decision? |
| Target | Quantity of interest, population, unit, time horizon and intended use |
| Observation | Data version, sampling, label or proxy, exclusions and independent units |
| Test | Model and comparator, information available, split, budget, outcome metric, uncertainty and relevant controls |
| Support | Short quote with locator, experiment or table, result, limits and access level. Distinguish a reported finding from an interpretation you supplied. |

If searching, use synonyms for the construct, the method and the strongest rival. Check related fields, later versions and follow-ups. Record terms, date, sources and access. Count versions of a paper together. Mark unseen sections as unknown. Compare the proposed claim with the actual test in the closest paper.

- **Settled in scope.** Drop the specific claim to be first if the same question has been answered with evidence that bears on it. If repeating the test addresses real uncertainty, specify what an independent replication could resolve.
- **Partly settled.** Preserve the result as a foundation or baseline. Identify the extra inference needed to use it elsewhere and why a different answer is plausible. A setting change needs a reason.
- **Contested.** State two interpretations that fit the observations and the smallest comparison on which they predict different outcomes. A test of a known limitation can matter. Credit whoever raised it.
- **Unknown.** Name the experiment or appendix that would settle overlap. Do not equate inaccessible evidence with novelty.

A single paper may play several roles for different claims. If the reader can accept every result in that paper and still disagree about the proposed inference, spell out why. If the challenge depends on attributing a stronger conclusion than the authors made, drop that attribution. Locate a downstream use that actually makes the inference or mark it as a hypothetical application.

## Seven places to look

Choose the one or two that bear on the claim. These are prompts for reading. None establishes that an author made an error.

| Probe | Possible rival | Smallest useful check |
|---|---|---|
| Construct validity | New wording or a redesigned website looks like a strategic pivot | Compare style-only edits with independently documented product or market changes. Check missing snapshots, including failed firms. |
| Reference labels | Accuracy on majority votes hides poor recovery of the vote distribution | Score both targets separately. Check panel size, assignment and uncertainty before generalising to a population. |
| Information access | Future revisions, model pretraining or a repeated entity supply the apparent signal | Reconstruct availability dates, include a period-safe comparator and separate entity overlap from time drift. A model release date alone says little about individual examples. |
| Independence | Repeated model samples or loans from one borrower inflate effective sample size | Identify the independent unit. Group or resample at that level and preserve paired predictions. |
| Mechanism | Gains credited to edges come from extra node information | Compare the matched feature-only learner and a graph control preserving relevant structure. Distinguish refitting without information from perturbing a fitted model. |
| Generalisation | A familiar cohort masks failure on a future or unfamiliar group | Compare time and entity splits separately, with labels matured at each cutoff. State which deployment each split represents. |
| Decision value | Better ranking leaves the actual decision unchanged | Compare against the available policy under stated thresholds, capacity and costs. If unknown, vary them or bound the claim to prediction. |

## Keep the alternative honest

Trace one chain in the existing opportunity entry. Cite the finding, mark the necessary premise as an inference, offer a charitable rival, specify a comparison and state what either answer changes. Check whether the proposed test quietly reuses the disputed proxy as its only truth criterion. A precise tie may rule out an important benefit. A wide interval leaves the comparison open.

Check feasibility against the user's actual constraints. When public archival data are required, verify the release, access route, terms for use and redistribution, labels, timestamps, selection and usable counts. Separate published totals from downloaded or filtered counts. If access or identification fails, narrow the claim or mark it blocked. Do not silently add participants, private data or a closed model. If the test needs pretraining, many large-model runs or a hosted model that can change, record that cost here, before the user commits to the idea.

## Work from a common practice to a defensible claim

Adapted from [Truong et al. (2026), §§1 and 4, pp. 20–22](https://aclanthology.org/2026.aacl-tutorials.3.pdf). This is a tutorial. Treat its six questions as prompts to investigate, never as evidence of how many researchers hold a belief.

1. State the actual observation and the claim someone draws from it. Locate a source for the link or call it a hypothetical use.
2. Say when the link is reasonable. Preserve the strongest narrow claim the evidence supports.
3. Identify the premise needed to go further. Give a plausible circumstance in which that premise fails and what each account predicts.
4. Name the more defensible claim and the smallest new observation that could extend it. A larger sample helps sampling uncertainty. If the wrong quantity was measured, seek different evidence.

Choose a relevant question. Do several scores share the target or a nuisance factor? Are different item samples linked on a comparable scale? Does a translation shift particular items or model families? Do both the system and outcome match deployment? Could optimising the score neglect the intended outcome even within the rules? Whose preferences might an average hide, even on a private test?

## Three ways to challenge a premise

**Counterexample.** [Baan et al. (2022), §§3–5, Table 1](https://aclanthology.org/2022.emnlp-main.124.pdf) ask what a metric should say about an oracle that returns the observed vote proportions. It always predicts the observed majority but has majority-based ECE of 0.25 on ChaosNLI-SNLI. The conflict arises when the intended target is the distribution of votes. Try a similar ideal case before criticising a metric. A majority decision can itself be a legitimate target.

**Scope of an existing technique.** [Afli and Frank (2026), pp. 42442–42448, Appendix B](https://aclanthology.org/2026.findings-emnlp.1992.pdf) name HTEB as their closest empirical precursor. HTEB is by the same two authors (Frank and Afli 2026a in their reference list), so the comparison is with their own earlier work. They organise existing techniques into a configurable protocol connecting a construct, item generation, validated transformations, repeated evaluation and reporting. Their SQuAD comparison shows how to report uncertainty even when rankings remain largely stable. For an integration claim, specify the inference enabled by connecting the parts, what the closest protocol already covers, and which observation would show that the extra work adds little. Attributing the comparison to these authors does not independently verify priority over HTEB.

**A disclosed boundary.** [Kohli (2026), Table 3, p. 97 and Appendix B](https://aclanthology.org/2026.pandora-1.4.pdf) varies the number of training votes per item, holds the items fixed and retains 100 votes per validation item for checkpoint selection. Ten training votes recover about 91% of the reported improvement in KL divergence and 74% in entropy correlation relative to the hard-label baseline and the 100-vote endpoint. The author explicitly separates this experiment from a joint budget problem.

A hypothetical user might assume the same recommendation survives when validation votes also cost money. A rival explanation is that noisier selection changes which allocation wins. Compare allocations with the same total development budget on a common untouched test set. Report how precisely a stable result bounds any change in performance. A reversal would qualify an allocation decision. Neither outcome refutes the original conditional result.

[Zhang, Gong and Choi (2021), §2, §4.4 and Tables 2, 4 and 11](https://aclanthology.org/2021.emnlp-main.601.pdf) already compare alternative ways of distributing training labels. Their Table 11 gives a concrete 6,000-label example. Search further for joint validation budgets, selection under noisy labels and allocation across items before treating the new comparison as open. These readings illustrate how to reason about overlap. They do not establish priority.
