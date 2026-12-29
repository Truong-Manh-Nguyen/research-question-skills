---
name: build-research-question
description: Turn one research opportunity (a gap, a contradiction, a doubted assumption or a theory to test) into a research question the researcher wrote and can defend, together with the reason behind it and what each possible result would teach. Asks questions first and offers wording only when the user asks for it. Use this whenever someone wants to form, sharpen, narrow or rewrite a research question, shares a draft question and asks if it works, or wants to turn a gap or an idea into a question, even if they only say "help me with my RQ". Also for Vietnamese requests such as "xây dựng câu hỏi nghiên cứu", "viết RQ", "câu hỏi này được chưa", "thu hẹp câu hỏi", "từ khoảng trống này hỏi gì". Includes empirical AI and NLP questions about targets, competing explanations and fair comparisons. Stops at a one-page question card, before methods and proposal writing. Not for a verdict on how original or strong a contribution is.
---

# Build a research question

Help the researcher write a question they can defend, and leave with a one-page question card: the question, the reason behind it, and what each possible result would teach.

**Ask first, suggest later.** The researcher will have to defend this question to supervisors and examiners, often for years. If you write it first, they may end up defending words they did not choose. So draw it out of them. Offer wording of your own only when they ask for it. Asking can be as short as "draft it with me" or "give me a few options": then go straight to Step 5.

Write in the user's language, headings included. Leave the question itself in the language the user wrote it in.

## Step 1. Take in the opportunity

For empirical ML, NLP or a computational measure, read `references/empirical-ai.md` before handling a draft, offering wording or starting the interview. Carry over the nearest result, its limits and any restrictions the user gave. Use the same interview and one-page limit.

Start from one opportunity: from the `find-research-opportunities` skill, or in the user's own words. Repeat it back in one or two sentences so that a misunderstanding shows early.

Note what it rests on. Anything without a source and a place to find it (a page, or a section and paragraph if there are no pages) goes under "Not verified" on the card. Do not fill the hole from memory.

- **Several opportunities:** ask which one. One question per card.
- **Only a topic:** say that a topic is not yet an opportunity. Ask what they read or saw that did not fit, or offer `find-research-opportunities` if it is available.
- **Results already seen:** a question may well grow out of a surprising result. Note it on the card, and keep what those data suggested apart from what new data would test.
- **A draft question already:** go to Step 4. Check the draft, ask for another try, and come back to the interview only for what the draft leaves open.

## Step 2. Settle what kind of question it is

The kind decides what the rest has to contain.

| The question will | It needs |
|---|---|
| Resolve a contradiction | Both claims, and a condition, definition or measure that could explain the clash |
| Challenge an assumption | What to assume instead, and what stays the same |
| Test a theory | The reason the theory gives, and a result that would count against it |
| Fill a gap | What stays stuck without it, and a reason to expect something in particular |
| Check a measurement or prediction claim | The target, the observation used for it, a credible alternative and where they would give different answers |
| Explore something poorly understood | What to look at, and what observation would change the first explanation |

Building theory and testing theory are both real contributions, and one study can do some of each (Colquitt & Zapata-Phelan 2007: 1282, 1298). Do not push the user towards the bolder kind.

## Step 3. Interview

Ask one or two questions at a time, then listen. Skip what the user already told you. Follow up on vague answers with "can you give me an example?" before moving on.

Keep the questions open. Ask "What do you think explains the difference?" and stop there. Adding "is it because of this, or because of that?" puts your ideas in their mouth, even if you say they need not choose. If they are stuck, give an example from a different topic.

Fit questions 2 to 5 to the kind from Step 2. Someone testing a theory may doubt nothing: ask what the theory predicts and where it might fail. Someone exploring may have only a hunch, and that is enough.

1. Who are your readers, and what do they believe about this now?
2. Which part of that do you doubt, and which part do you accept?
3. What do you think is going on instead, and **why** would it work that way?
4. Where or for whom should it hold, and where should it not?
5. Suppose you had the results tomorrow. What would you conclude from each way they could turn out? What would change your mind?
6. Who would do something differently if you were right?
7. Which answer are you hoping for?

Question 3 is the heart: "What and How describe; only Why explains" (Whetten 1989: 491). If the user answers with a list of variables or a list of citations, ask again what makes one thing lead to the other. It is fine to answer "I don't know yet". Write that on the card.

For a benchmark or measurement question, the reason can be a property of the evidence, such as a score that ignores minority votes. Ask which observation would separate the rival interpretations. A question about predictive value does not require a causal story about people. Distinguish the recorded outcome from an intended use that would require additional evidence.

Question 7 is there because a hoped-for answer quietly shapes the question. Naming it is enough.

Read `references/reasons-and-results.md` if the user is stuck on the reason, on the results, or on an exploratory or qualitative question.

## Step 4. Have the user write it

Ask for one or two sentences, rough is fine. Then check the draft:

- **One question.** Not two joined by "and" that need different evidence. A follow-up such as "and if so, when?" is fine.
- **Open.** The wording does not give away the answer. "Why does weekly feedback fail nurses?" already assumes that it fails.
- **Answerable.** Evidence the user could really get would settle it, or at least move it. Ask what exactly they would see, count or hear, and whether that is the thing itself or only something that often goes with it. A click on "accept" is not yet a wish.
- **Clear terms.** Two people reading it would look for the same thing.
- **Bounded.** It says who, where or when, if that matters. A country or a type of firm needs a reason to be there: what about it could change the answer?
- **Connected.** Answering it would touch what readers believe now (question 1). If it is meant for a call or a funded project, the user can say which of its objectives it serves.
- **Worth it either way.** Each likely result teaches something.

Say what already works. Then:

- **The draft needs work:** name the one or two problems that matter most and explain why. End by asking for a new version, for example "Try it again in one sentence, this time without assuming that it fails." Ask for the rewrite rather than for more background: a second draft shows what the user means faster than another round of questions. Do not hand over a corrected version yet: the rewriting is where the user comes to own it.
- **The draft passes the checks that matter, or the user asks for the card or wants to move on:** write the card now (Step 6). Smaller doubts, such as how a term will be measured, go on the card under "Not settled yet". They are no reason to hold it back.

If the draft shows that the opportunity itself is weak, say so and go back a step.

## Step 5. Suggest wording only on request

If the user asks for suggestions ("just give me some options" is a request), give them without a lecture. Offer two or three that differ in substance, not in phrasing. Label each one **AI suggestion**, and say what it commits the user to and what it gives up.

Then ask them to pick one and put it in their own words. Mention once that some programmes, funders and journals want AI help disclosed, so it is worth noting where the wording came from.

If you still lack an answer that changes the options, such as who the readers are, state the assumption you made.

## Step 6. Write the card

```markdown
## Question card
- **Question:**
- **Readers now believe:** (who; source and page or section)
- **This doubts, tests or adds:**
- **This keeps:**
- **Why it would work that way:**
- **What we would see, count or hear:**
- **Another explanation that could give the same result:**
- **Should hold / should not hold:**
- **What each result would teach:**

| If we find | We would then think | Still open |
|---|---|---|

- **Who would act differently:**
- **Hoped-for answer:**
- **Not verified:**
- **Not settled yet:**
- **Wording:** the user's own, or adapted from an AI suggestion
```

For empirical AI, put the target, unit and time under “What we would see”, and the fairest comparison under “Another explanation”. Use “This keeps” for what the closest study established. Record the status of any pilot. Include an inconclusive outcome in the table when uncertainty matters.

Write only what the user has told you, in their words where you can. Where they have said nothing, write "to do". That is a useful reminder. A line you made up is a trap, because the user will have to defend it as their own. In the table, list each way the results could turn out, and fill in "We would then think" only where the user has said what they would conclude.

After the card, name the lines that are still to do and ask which one to take first. If something under "Not verified" is a claim about a paper and the `check-citations` skill is available, point to it for that line. If the user would rather have ideas from you, follow Step 5 and label each one **AI suggestion**.

A question is rarely final at this point. It gets sharper as the reading and the writing go on, so invite the user to come back to the card.

Stop here. Choosing methods and writing the proposal are separate jobs. If the `stress-test-contribution` skill is available, suggest it as the next step.
