---
name: find-research-opportunities
description: Read a small set of papers and find research opportunities worth pursuing, such as contradictions, gaps that matter, hidden assumptions and theories worth testing, each tied to a quoted passage and page. Use this whenever someone shares papers, a literature review or a topic and asks for a research gap, what a field takes for granted, what to study next after reading them, how to problematize a literature, or whether these papers leave a gap open, even if they only say "find me a gap". Also for Vietnamese requests such as "tìm khoảng trống nghiên cứu", "tìm giả định ngầm", "mấy bài này còn thiếu gì", "nên nghiên cứu gì tiếp". Includes empirical AI, ML and NLP papers with overlapping benchmarks. Returns a short list of opportunities to choose from, not a finished research question. Not for plain summaries, for writing a literature review, for turning a gap already chosen into a question, or for judging the gap claim in a draft the user wrote.
---

# Find research opportunities

Give the researcher a short list of opportunities they could defend in front of an expert. Each one shows the passage it rests on, says what is open or doubtful, and says what would change if it were settled.

Two failures make such a list worthless. The steps below exist to catch them:

- **A gap nobody needs filled.** "Nobody has studied X in country Y" is true of almost anything.
- **An assumption nobody holds.** It is easy to read a belief into a paper and then knock it down. Experts notice at once.

Write in the user's language, headings included. Keep quotations in the original language.

## What you need

- **Papers.** Finding assumptions takes in-depth reading of a few key texts, backed by broader reading around them (Alvesson & Sandberg 2011: 256). Three to eight papers is a workable number. Good choices are a study that set the direction of the field plus later work that builds on it, an authoritative review, or a few recent and influential pieces. With a long list of results, start from a recent review, go back to the theory it rests on and forward to the newest studies, and name about five papers to read first, each with one line on why. Say which are preprints.
- **Audience.** Which readers should care: a field, a journal, a supervisor, a programme.

Ask only for what is missing, and start with what you have.

**A topic but no papers.** Do not build a literature from memory: remembered papers and remembered gaps are often wrong. If you can search, search, keep a log (where, which terms, which date) and read what you find. If you cannot, ask for the papers.

**Only one or two papers.** Go ahead, but speak about those papers, not about "the field".

## Step 1. Log what you read

For each paper, give the verified title, author, year, primary link or DOI when available and access level (full text, sections read, or [Abstract/Snippet only]). Make no claim about a part you did not read.

## Step 2. Make a card for each paper

Note the question, the main claim, the explanation behind the claim, the evidence (design, sample, setting, how the key things were measured) and the limits the authors admit, with page numbers.

Look hardest at the last two. Assumptions tend to hide in how things were measured, and the authors may already concede them among the limits.

**When a paper is close to the proposed idea**, compare the specific claim, target, explanation and evidence. A paper can settle a result, supply the baseline for a new test and leave a premise open at the same time. Record which part it actually settles. A different dataset or model alone gives no reason for a different answer.

For empirical AI, NLP, data mining or a computational measure in social science, read `references/empirical-ai.md` now. In the existing entry show when the claim holds, where it could break and which narrower claim survives. Use only checks relevant to that inference. Carry any data, model or participant restrictions forward. When a candidate needs a test that separates it from a rival explanation, read `references/exemplar-moves.md` and pick one move.

## Step 3. Look for four kinds of opportunity

| Kind | What it looks like | It counts only if |
|---|---|---|
| Contradiction | Papers disagree about the same thing, in findings or in explanation | The conflict is still there after you compare definitions, measures and settings, or the difference itself explains something |
| Gap | Something relevant is unstudied or believed without evidence, or two lines of work that bear on each other never meet | You can say what stays wrong or stuck while it is unknown, and for whom |
| Hidden assumption | Papers rely on something they never argue for | The passage needs it to make sense, and its authors would recognise it as theirs |
| Theory worth testing | An explanation is widely used but rarely tested, or its limits are unknown | You can say what result would count against it |

Read `references/opportunity-types.md` before you write up the list. It shows how to find each kind, with weak and better wording.

No kind is better by default. A careful test of an existing theory is a contribution too (Colquitt & Zapata-Phelan 2007: 1282), and strong opportunities often mix kinds. A contradiction between two papers, for example, often points at an assumption one of them makes about measurement.

## Step 4. Write a record for each hidden assumption

The assumptions that matter are mostly implicit (Alvesson & Sandberg 2011: 256), so you will be inferring them. Keep the inference in plain sight so the user can check it. Read `references/assumptions.md` first: it has five types to look for, four probes and a worked example.

```
Passage:            "exact words" (Author Year: page), one to three passages
Assumption:         one sentence, marked as my inference
Why it is needed:   if this were false, which claim, measure or design choice would stop making sense?
Another reading:    the most charitable way to read the same passage
Who holds it:       named papers, and whether they argue for it, rely on it silently or only hint at it
Still in use:       later work that questioned or changed it, or "not found in these papers", or "not checked"
Evidence against:   with source, or "none in these papers"
Verdict:            keep, weak or drop, and why
```

Before you keep one, run three checks:

1. **Did the authors already say it?** Search the introduction, limitations and discussion. If they raise the point themselves, it is not hidden. Say so.
2. **Is your sentence stronger than the passage?** If the passage says "in this setting" or "may", yours must too. Words like "always", "only" and "completely" need a passage that says them.
3. **Has later work moved on?** If a later paper already challenged the assumption, the opportunity is not that nobody noticed. It is whatever that paper left open.

If a record fails, move it to "Considered and dropped". That list is useful to the user: it shows which tempting ideas do not survive. A weak record can stay if you say under "Unsure" what is weak about it.

## Step 5. Check your own side

For each opportunity you keep, say in a sentence where the doubt comes from. Applying another school's ready-made view mainly repeats that school's own assumptions (Alvesson & Sandberg 2011: 252). It can still be a useful application, so call it that. If the opportunity flatters a theory or result the user already favours, say that too.

Then try to lose it. If search is available and permitted, look for the closest test, including under other names and in follow-up studies. Check the experiments and appendices that could settle the point. Otherwise limit the comparison to the material available. Distinguish an explicit limitation, an inferred premise and an actual test. Withdraw a claim to be first when the prior test establishes the same result. Keep a replication only if there is a reason to repeat it. Check whether the user can actually obtain the data and what that evidence could establish.

## Step 6. Report

```markdown
## What I read
| Paper | Read | Main claim |
(if you searched: where, which terms, which date)

## Opportunities
### 1. Short name (contradiction, gap, hidden assumption or theory worth testing)
- **Now:** what current work says or takes for granted, with quote and page
- **Closest test:** which part is settled, by which evidence, and which part is unverified
- **Open:** what is unresolved or doubtful, and why
- **Why it matters:** who would think or act differently if this were settled
- **Unsure:** what could make this opportunity disappear
- **Next check:** the paper, search or evidence to consult first. For empirical AI give the simplest comparison that could separate the explanations and what a tie would mean.
(for a hidden assumption, add its full record)

## Considered and dropped
- Candidate: why it failed

## Not checked
```

Give five opportunities or fewer, strongest first, with one sentence on why that order. The order is your recommendation. Keep each line to one to three sentences: the user has to compare the opportunities, and the detail can wait until they pick one.

Use these four sections and add no others. A closing summary only repeats the list, and a draft research question belongs to the next step, after the user has chosen.

If nothing holds up, say "I cannot defend an opportunity from these papers" and name the paper or search that would help.

If at least one survives, end by asking which one the user wants to develop. That choice is theirs. Once they have chosen, and if the `check-citations` skill is available, offer to check the passages behind that opportunity before anything is built on them. Then the `build-research-question` skill, if available, takes over.

## Keep the list honest

- A search shows only what it covered. With a logged search, write "we found none in Scopus with these terms", not "no study exists". Without one, write "none of the four papers here...".
- Give the printed page. If there is none, give the section and paragraph, or the PDF page marked as such. Never guess a page number.
- Use quotation marks only for words copied from a page you read.
- Mark anything that comes from general knowledge as "from general knowledge, not checked".
- Do not score opportunities on your own initiative, and never predict publication. Whether readers find one interesting is a question for readers: suggest one or two people from the audience to try it on (Alvesson & Sandberg 2011: 259).
- If the user asks for scores and names the criteria, give each score with its reason. List fatal problems apart from the total (already answered, no data, cannot be measured), because a high score elsewhere does not cancel one. Say that the numbers help to compare these few ideas and measure nothing else.
