# Checking claims about computational evidence

Use this inside the citation table. Inspect the claim-bearing experiment, its notes and any later robustness check. Record the version and the sections actually read. An abstract or search snippet cannot verify a table. If the full paper is inaccessible, identify which comparison still needs checking.

## Trace each assertion to its evidence

1. **Split the sentence.** “Method A beats B and therefore reduces cost” makes a comparison and a decision claim. Check them separately. An author may report the first while the user infers the second.
2. **Locate the number.** Give page, table or figure, row, column, task, split and relevant footnote. Keep the header and units. For plots, label estimates as approximate. Do not infer extra decimals.
3. **Reconstruct the comparison.** Check versions of models and data, label source, unit of analysis, exclusions, comparator inputs, validation and test access, and timing. Is the value a best run, mean over seeds, pooled estimate, improvement or absolute level? State what the uncertainty refers to.
4. **Read the qualifications.** Look for ablations, incompatible runs, exceptions, costs excluded, appendix conditions, corrections and differences between preprint and final version. If code and paper differ, report the discrepancy with both locators. A repository proves only what its inspected version contains.
5. **Scope the verdict.** Quote the shortest decisive passage or transcribe the relevant cells with their headers. Mark your own arithmetic and inferences explicitly. If a material condition is unread, withhold support for the stronger claim.

## Common changes of meaning

| Sentence implies | Evidence to look for |
|---|---|
| Human disagreement is preserved | Distribution of held-out judgements, panel and metric. Majority accuracy alone leaves this open. |
| The score covers the whole test set | How many items were attempted, and what happened to refusals, parse failures, abstentions and filtered items. A rate over scored items is a different claim. |
| Human labels were saved | Count items and votes in training, prompts, validation, early stopping and calibration. Report evaluation separately. Check whether the paper claims only training savings. |
| The model saw future events | Documented dates of exposure and availability. A drop after masking is evidence of sensitivity, with several possible causes. |
| The graph explains the improvement | Matched information and controls for edges. A feature removal result and reliance of a fitted model answer different questions. |
| A proxy establishes real behaviour | Independent evidence linking the proxy to the behaviour. A predicted decision is different from an observed action. |
| No meaningful effect | Bounds precise enough to exclude a stated material difference. Check what the authors actually concluded. |
| Data are publicly reproducible | Working release and terms for this use, version and fields. A paper's sample size cannot establish a current download count. |

### Worked example with invented data

A fictional table on p. 6 reports test accuracy A = 82% and B = 80%. Its note says “Both models used all validation votes.” The user writes “A raises accuracy by 2% with no validation labels.”

- The measured difference is **2 percentage points**. The relative change is **2.5%** using B as the denominator. Mark both as calculations. Correct the ambiguous unit and retain the test setting.
- The validation clause is contradicted by the note. Treat it as its own claim, even when the main table is correct.
- Neither cell establishes statistical significance, operational savings or generalisation to other corpora.

## Checks that change a reading of a published result

**Name the target and the tuning set.** [Baan et al. (2022), Table 1 and Appendix C](https://aclanthology.org/2022.emnlp-main.124.pdf) report a change in RoBERTa majority-based ECE from 0.14 to 0.03 and in mean DistCE from 0.26 to 0.22 on ChaosNLI-SNLI. The temperature was chosen on the in-domain test set as an oracle exercise. Do not present this as an independently tuned deployment result. The OOD evaluation reused the in-domain temperature.

**Recompute the denominator.** [Zhang et al. (2021), Appendix C, Table 10, p. 7632](https://aclanthology.org/2021.emnlp-main.601.pdf#page=13) describe a common 150K budget. Using the displayed counts, 0.5K × 20 + 130K gives 140K and 5K × 5 + 145K gives 170K. Those totals are our arithmetic. The discrepancy leaves the actual allocations unresolved. One possible reading is a misprint in the example counts: 1K examples in each multi-label row gives 150K exactly. This is our guess, and nothing on the page confirms it. Check code, corrections or an author clarification before asserting equal budgets for these rows. Do not extrapolate to other tables. Table 11 separately documents a consistent 6K example.

**Separate an illustrative plan from execution.** [Afli and Frank (2026), Appendix B.1–B.3 and Tables 3 and 6](https://aclanthology.org/2026.findings-emnlp.1992.pdf) outline a human validation scheme, but explicitly describe the SQuAD feasibility run as using automatic checks. The hypothetical annotation count does not establish that people judged those examples. Report what the checks can verify.

**Read the reference scale.** [Kohli (2026), Tables 1 and 3, Appendices B and D](https://aclanthology.org/2026.pandora-1.4.pdf) reports fractions of improvement relative to a hard-label baseline and a 100-vote endpoint. These are neither classification accuracy nor fractions of the total annotation budget saved. Use the baseline from the same experiment and preserve the distinction between model seeds and subsampling seeds.

**Cite the version that carries the claim.** [Adebayo et al. (2018), arXiv v3, p. 5, footnote 5](https://arxiv.org/pdf/1810.03292) corrects their own earlier text: a previous version said Guided Backprop was entirely invariant, and the authors now say that is not the case. A sentence that relies on the earlier wording is out of date even though title, authors and year match. Compare the version the user read with the latest one, and name the version in the finding.
