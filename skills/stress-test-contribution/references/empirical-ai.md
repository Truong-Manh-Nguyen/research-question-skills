# Reviewing an empirical AI contribution

Use the tests allowed by the input length. A short question may support a critique of the target or premise while leaving data and implementation unknown. Report one decisive objection and the least work that would resolve it. The examples in the comparison table are hypothetical. Published cases are linked separately.

## A and B. What survives the closest paper?

State the smallest claim that would be new. For each close paper distinguish what the authors demonstrated, what they acknowledged and what the user infers. Compare target, population, time, mechanism if claimed, measurements, comparator, information, controls and observed result. Give the relevant locator and mark access as full text, sections read, abstract or snippet. Keep any search log short.

- If evidence already establishes the same result under the relevant conditions, withdraw the “first” claim. A new model name or year needs a reason to expect a different answer. If no independent purpose survives, say so.
- If the result is established but its interpretation is disputed, ask what observation could favour each interpretation. Retain the finding as a baseline. An acknowledged limitation can motivate this test.
- If replication is the aim, identify the specific uncertainty and the independent evidence that could reduce it.
- If part of the claim survives the overlap, ask what a reader could now do or conclude that the closest paper did not already allow. If the answer is only “the same finding on one more dataset or model”, the remaining difference is too thin to carry the contribution. Say so, and name the one result that would make it matter.
- If the relevant comparison is unread, withhold the overlap judgement. Do not penalise the user for an experiment you have not checked.

For an AI or analytics reader, ask what changes in measurement, evaluation, prediction or decision making. A measurement or evaluation contribution can stand on its own. For an innovation or management reader, name the contested organisational inference and why competing accounts predict different observations. If the study supports only a measurement claim, say so. Use separate verdicts when requested. A programme's fit or a supervisor's availability needs its own evidence.

## C, D and H. Try the strongest fair rival

Name a simple credible comparator first and a stronger matched comparator if one is needed to interpret the result. Match data access, tuning opportunities, timing and prediction target. Check whether the proposed control removes valid signals along with the suspect one. Use the smallest comparison that can actually change the conclusion. List every difference that remains between the two sides, such as input length or tuning effort. Each is a rival explanation until it is separated.

| Claim | What else fits the result? | Minimal diagnostic |
|---|---|---|
| An LLM memorised later outcomes | Time drift, loss of sector context under masking, revised filings or repeated entities | Establish as-of features, compare a historical text model and a strong tabular model, then vary identifiers while retaining sector context. Report sensitivity. Attribution to memorisation requires independent evidence of exposure. |
| Graph structure adds signal | The graph pipeline sees extra history or future edges | Fit a feature-matched non-graph learner on past-only data. If needed, add a degree-preserving edge control within eligible time windows. |
| Recourse expires after retraining | Threshold policy or borrower attributes changed | Freeze the original case and action, vary model and threshold separately, then test feasible changes. A simulated score reversal alone says little about actual borrower behaviour. |
| Web text detects pivots | Style, archive selection or new templates change embeddings | Compare known style edits and independently dated market changes. Audit missing snapshots by cohort. Limit the target to observable firms if necessary. |
| LLM votes add human information | Repeated draws reduce model sampling error or act like smoothing | Compare vote shrinkage and a trained text model at the same information budget. Evaluate on separate human votes or items appropriate to the target. |

**Budget check.** Define the currency first. Count distinct human judgements exposed anywhere in development, including prompt examples, training, calibration, selection and early stopping. Count a reused vote once for acquisition cost and log every use for leakage. Track items, votes per item, model calls and compute separately. With 100 items × 3 training votes plus 20 validation items × 10 votes, the pipeline uses 500 development votes. A rival allowed only 300 has a different budget. Keep a common untouched evaluation pool separate and report its cost. When prices differ, equal vote counts may still cost different amounts.

**Denominator check.** Ask how many items were attempted and how many were scored. Unparseable outputs, refusals, abstentions, timeouts and filtered items must be counted and reported per system. If 200 items were sent and 40 answers from A could not be parsed, 120 correct out of 160 is 75% of scored items and 60% of attempted items. Dropping failures can reverse a ranking when systems fail at different rates. Ask for both figures, or a stated rule for scoring a failure.

**Feasibility and repeatability check.** Compare the planned runs with the compute, money and time the user states. If those are unknown, list them under “Not checked”. For a hosted model ask for the exact version, access dates, settings and saved outputs. An undated model name cannot be rerun, and a later difference may come from the provider and not from the method.

**Access check.** Apply only the constraints the user set. For public-only work verify the download route, release version, permissions, label definition, time coverage and usable sample after exclusions. If these are unknown, list them. Distinguish an unavailable design from a falsified claim. Under a no-participant constraint, use existing independent evidence or narrow the target.

## When the critique depends on a benchmark

Use the narrowest applicable check. [Afli and Frank (2026), §§2–7, Appendices B–C](https://aclanthology.org/2026.findings-emnlp.1992.pdf) distinguish uncertainty within a fixed setup from sensitivity to changes in that setup.

- A claim about one fixed test can stand on that test. For a transfer claim, identify one relevant change, hold other factors fixed where possible, and justify why it still measures the same construct. For a rewritten QA item the answer should remain valid. For a changed logic puzzle a verifier can certify a different unique answer.
- Track accepted variants, unchanged fallbacks and model failures separately. Resample the independent parent unit, keeping paired conditions together. Repeated runs quantify run variation. They do not create new independent source items.
- In the SQuAD example, overall rankings were stable. The five paired intervals for the highlighted pair all included zero (Tables 4–5). An observed rank swap cannot by itself establish superiority. Report the range of plausible changes and the decision it would affect.
- If the user rules out new participants, prefer tasks with independently checkable answers or existing validation evidence. Automated checks may only verify surface properties. Name any remaining semantic uncertainty.

For deployment claims apply [Truong et al. (2026), §4, C4–C6](https://aclanthology.org/2026.aacl-tutorials.3.pdf). Compare both the evaluated system and the measured outcome to what would be deployed. Consider an optimisation that raises the metric while leaving the intended outcome unchanged, and ask which groups the average represents. Describe these as possible mechanisms until tested.

For disagreement claims, check the comparator already studied. [Kohli (2026), §6 and Appendices G–I](https://aclanthology.org/2026.pandora-1.4.pdf) includes a vote holdout, Dirichlet smoothing and an analysis of Dawid–Skene on DICES. If only per-item frequencies are available, splitting votes cannot establish generalisation to previously unseen people. A claim about new raters requires linked identifiers or another independently sampled panel. An improvement against a vote distribution alone cannot settle which latent truth model is correct.

## E and F. Could a loss or tie change anything?

Check the effective independent unit and whether comparisons are paired. Repeated seeds, loans or generated votes need an independence argument. Identify a meaningful benefit or harm and its uncertainty. A precise bound may rule out useful effects. A wide interval crossing both benefit and harm leaves the question unsettled. If no threshold is justified, report the range without declaring equivalence.

Separate exploration from a locked comparison. If a pilot drove selection of the winning split, metric or prompt, an independent evaluation is needed for a confirmatory claim. If a decision benefit is claimed, require a policy or loss function and plausible costs. A ranking metric alone supports a ranking claim.

Fold the critique into the standard report. Under “Weakest point” quote the problematic words, name the rival, and say which result of the smallest check would change your verdict. If the supplied evidence already resolves the rival, discard the objection.
