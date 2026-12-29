# From an empirical AI result to an answerable question

Use within the interview. Ask only the next missing question or two. When the user has supplied a draft, critique it first. When asked for a card, retain their wording and leave missing answers open. The examples below are teaching material, never the user's own evidence.

## Keep the question at the right level

Start with the strongest result the user accepts. Ask what further inference they doubt and what a reasonable reader could believe instead. If a paper already covers the proposed target and test, clarify what uncertainty would justify replication. Do not silently invent a boundary condition.

| Aim | Open prompt | Where the answer belongs |
|---|---|---|
| Measure a construct | What would show that this score tracks the thing you care about? | What we would see |
| Compare procedures | What information and resources should each have when the prediction is made? | This keeps |
| Explain a difference | Which observation would distinguish your account from another explanation? | Why and another explanation |
| Establish transfer | Where do you expect the result to change, and why there? | Should hold / should not hold |
| Evaluate a decision | What decision could change and how large a difference would matter? | Who would act differently |

For an empirical comparison, make the target intelligible in plain language. Capture the unit, population, prediction time, comparator, and outcome that would answer the question. A particular architecture is optional. Leave hyperparameters and implementation for later.

For two audiences, keep one target per card. A computing reader may care about whether a measurement procedure survives a distribution shift. A strategy reader may care about when firms actually change markets. If only wording is observed, the second claim needs separate support. Ask which inference the user wants to defend. Do not manufacture a management contribution by changing the audience label.

## Interpret the possible results

Use the smallest difference that matters to the stated decision if the user can justify one. Leave it unsettled otherwise. A statistically inconclusive result does not establish equivalence. Keep a pilot that motivated the question separate from any later independent check. Mark reused test outcomes as exploratory.

### Hypothetical example for a researcher who asks for wording

**AI suggestion** — “For new items from the same annotation process, how much does a text model improve prediction of held-out votes over a count-based estimate given the same development labels?”

This commits to predicting votes under that process. It leaves the views of a broader population open. If the comparator needs votes on the new item, both systems must have those votes or both must face a cold start. Specify which case matters. Do not adopt this example for a researcher who has not requested suggestions.

| Observation | Possible lesson if the researcher endorses it |
|---|---|
| Clear benefit on unseen items | Text helps for that information set. A causal account of why annotators disagree remains open. |
| Rival wins | The extra procedure may be unnecessary there. Check whether the rival had privileged inputs. |
| Difference tightly bounded inside a justified tolerance | Either procedure may serve this target at the chosen precision. Cost may decide. |
| Interval includes a meaningful gain and harm | The evidence cannot yet guide the choice. |

Ask whether the comparison can be run with the compute, budget and time the user has. If it cannot, look for a smaller comparison that answers the same question before narrowing the claim. When a hosted model is part of the evidence, the question is about a named version on given dates. Put both on the card, and put “may not be repeatable if the provider retires or changes it” under “Not settled yet”.

For a no-participant project, check whether independent votes or other validation evidence already exist. If the required target is unavailable, state that limit. Keep the question open to a null finding and avoid treating the direction seen in a pilot as a premise.

## Two source-based interview moves

[Herrmann et al. (2024), §§3–5 and glossary, PDF pp. 5–9 and 19–20](https://proceedings.mlr.press/v235/herrmann24b.html) distinguish exploration to understand a phenomenon from exploration while developing a method. They describe a continuum of evidence towards confirmation. Ask what the researcher knew before inspecting results and what remains independently testable. A well-bounded exploration can succeed by refining a concept. Do not force a directional hypothesis, a new architecture or a claim of superiority.

[Truong et al. (2026), §§1 and 4, pp. 20–22](https://aclanthology.org/2026.aacl-tutorials.3.pdf) distinguish observed performance, capability claims and intended use. On the card, keep the observation under “What we would see”, the extra premise under “This doubts, tests or adds”, and any unsupported deployment claim under “Not verified”. If only successful tool calls are recorded, ask what could reveal whether the intended outcome occurred. Without independent evidence, bound the question to the recorded behaviour. The prompts and the vote example here are our applications.
