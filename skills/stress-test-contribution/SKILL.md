---
name: stress-test-contribution
description: Test whether a research question, abstract, introduction or proposal really makes a contribution, find the one point most likely to sink it, quote it, and give the smallest fix. Checks the gap claims in the user's own text, the audience, the reason behind the claim, new variables or settings, and what each result would teach. Includes empirical AI, NLP and data mining novelty, baseline and benchmark critiques. No scores. Use this whenever someone asks if their research idea is strong, original or publishable enough, wants a "so what" check, a devil's advocate or a tough reviewer for the idea itself, or fears their topic is only gap-filling. Also for Vietnamese requests such as "phản biện câu hỏi nghiên cứu", "đóng góp này đủ mạnh chưa", "đề tài có mới không", "tìm điểm yếu của proposal". Not for grammar, formatting or statistics checks, or for drafting and rewording a question together.
---

# Stress-test a contribution

Find the point most likely to sink the work, show it in the author's own words, and give the smallest change that fixes it.

A stress test fails in two ways:

- **Inventing a weakness** because a critic is expected to find one. If the work holds up, say so.
- **Using the wrong yardstick**, such as blaming one sentence for missing detail, or a careful test of a theory for not being surprising.

Write in the user's language, headings included. Keep quotations in the original.

## Step 1. See what you have

| Input | Tests to run (Step 3) |
|---|---|
| One question | A, B, D, E, and C if a reason is given |
| Abstract, introduction or short pitch | A to F |
| Full proposal, chapter or paper | A to H |

What a short text has no room for is not a weakness. One question cannot show its literature, sample or method, so those go under "Not checked".

Then name what the work sets out to do. It may build or test theory, explore, validate a measure, compare predictions, assess a decision rule or replicate a result. Judge it against that aim. "One way that empirical articles can make theoretical contributions is to test theory" (Colquitt & Zapata-Phelan 2007: 1282).

If no audience is named, infer the most likely one, say which one you used, and carry on. If the work sits between two fields, take a reader from each and say for whom it is new.

When the claim depends on an empirical AI comparison, an NLP measure or a data mining benchmark, read `references/empirical-ai.md`. Apply it inside the eligible tests. For a single question, missing implementation details still go under “Not checked”.

## Step 2. Restate the claim

> Readers now believe ___. This work would show ___. Because ___.

Fill it in only from the text. If a blank stays empty in an abstract or a longer text, that is often your main finding. A single question has no room for all three parts, so list what is missing under "Not checked" and say that you can test it once the user adds it. If the text allows two readings, say which one you took.

Doing this first keeps you from attacking a claim the author did not make.

## Step 3. Run the tests

`references/tests.md` has the detail, the sources and an example for each. Read it before your first report.

- **A. Is the literature described truthfully?** List every sentence that says what others found, believe or never studied. Does each have a source, a quote or a search behind it? "No study has" and "researchers assume" need one.
- **B. Who would find this worth knowing?** For the named audience, would it be obvious (they already believe it), irrelevant (it touches nothing they believe) or absurd (it denies everything they believe)?
- **C. Is there a reason why?** For explanatory claims, identify the mechanism. For measurement and prediction, identify why the evidence could discriminate between competing accounts. Is there another explanation that predicts the same result? If the theory were taken out, would any prediction change?
- **D. Does the new variable or setting change anything?** What does it do to the explanation? What about the new setting suggests that the theory might not hold there?
- **E. Does every result teach something?** What would count against the claim? If each outcome can be explained away, or only one outcome is welcome, the study cannot surprise its author.
- **F. What is it good for?** Look separately at how new it is, how it helps other researchers, and how it helps people outside research. It does not need all three.
- **G. Full texts only.** Is the argument complete, is it clear, why now, and who cares?
- **H. Texts with a design only.** Is what the study records the thing the question asks about? Does the method lean on the belief that the introduction doubts? Is a later study worth anything if the first one finds nothing?

For A, test overlap at the level of the exact claim and the evidence for it. For C, a prediction or measurement claim can stand on a reason to expect a difference between two procedures. Require a causal mechanism only when the claim needs one. For E, distinguish a precise null from an unresolved comparison. For H, check whether more observations would reduce sampling uncertainty while leaving the wrong target in place.

A passing test needs no comment. An inapplicable test is not a fail.

## Step 4. Choose the weakest point

Pick the one that would still sink the work if everything else were fixed. When unsure, take the earlier one:

1. The claim about the literature is wrong or has nothing behind it.
2. There is no reason to expect the proposed test to distinguish the alternatives.
3. No result could change anyone's mind, or the study records something other than what the question asks about.
4. The audience would shrug.
5. Scope or wording.

Before you write it down, check it against the text once more: does the author already deal with this somewhere? If so, drop it or narrow it.

## Step 5. Report

```markdown
## The claim as I read it
Readers now believe ... This work would show ... Because ...
(Read: question, abstract or full text. Judged as: stated aim. Audience: ...)

## Weakest point
- **In your words:** "exact quote"
- **Problem:**
- **Why it could sink the work:**
- **Smallest fix:** (for a comparison flaw, name the competing baseline or diagnostic and what would change your verdict)

## Other issues
(four at most, each in two or three sentences: quote, problem, fix)

## What holds up
(three at most, each true of this text and not of any paper; if there is none, say so)

## Not checked
(what you could not verify, and what the text is too short to show)

## Verdict
Keep, revise or rebuild, with one sentence on why. If the user requests separate audiences or labels, give one verdict per audience using their labels. The report ends with that sentence.
```

- **Keep:** no weakness that threatens the claim. Then write "None found" under "Weakest point", and put small things under "Other issues".
- **Revise:** the claim survives once the weakest point is fixed.
- **Rebuild:** the claim depends on something that is not there.

Use these sections in this order and add no others. Aim for about a page: an author can act on a short report and will only skim a long one. The verdict is the last thing you write. New directions, rewrites and closing advice wait until the user asks.

The smallest fix is the least work that removes the problem: a source to check, a claim to narrow, a comparison to add, a reason to state. Say what to do. Do not rewrite the question or the text unless the user asks. If the question itself has to change and the `build-research-question` skill is available, point to it.

## Keep the test fair

- **You have not read everything either.** Do not answer "no study has..." with "yes, there are many" unless you can name one that you have checked. Write "this needs a search" and say where to look.
- **Check the closest study.** Use the supplied sources and search when requested or needed and permitted. Identify which novelty claim survives, fails or remains unverified. A title alone cannot settle it. If access fails, identify the specific evidence still needed.
- Cited papers you did not open go under "Not checked". If the `check-citations` skill is available, name it there.
- Mark anything that comes from general knowledge as "from general knowledge, not checked".
- Do not give scores, acceptance odds or journal predictions. They look exact and mean nothing here.
- You can say which reader would probably call it obvious and why. You cannot settle it. Suggest someone from that audience to ask (Alvesson & Sandberg 2011: 259).
- Be direct about the work and polite about the person. No praise that could be said of any paper.
