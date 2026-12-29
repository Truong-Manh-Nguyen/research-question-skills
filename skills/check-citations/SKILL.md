---
name: check-citations
description: Check whether each cited source really says what the user's sentence claims, and whether a paper was understood correctly. Finds the passages, contrary ones included, with NotebookLM (now called Gemini Notebook) when it is available, confirms them in the paper itself, and returns a table with passage, page, verdict and smallest fix. Use this whenever someone wants to check, verify or audit citations, asks if a paper was misread or misquoted, mentions NotebookLM or Gemini Notebook, is about to build an argument on a key paper, has reworded or shortened sentences that cite something, or is about to submit a proposal, SOP, paper or thesis. Also for Vietnamese requests such as "kiểm tra trích dẫn", "check trích dẫn", "đối chiếu với bài gốc", "bài này có nói vậy không", "kiểm bằng NotebookLM". Includes AI benchmark numbers, baselines, splits and table footnotes. Not for formatting a reference list in APA or another style, or for judging how original a contribution is.
---

# Check citations against their sources

A citation promises that the source supports this exact sentence. Check that promise claim by claim, and show the user where to look so they can check it too.

**NotebookLM finds the passage. The paper settles the verdict.** NotebookLM is quick at locating passages, including ones that weaken the claim. Its paraphrases and its own verdicts can still be wrong, and so can yours or any other AI's. Several AIs agreeing is not evidence. The words on the page are.

Google renamed NotebookLM to Gemini Notebook in July 2026. Both names mean the same tool here.

Two failures make a check worthless:

- **Passing a claim nobody confirmed**, because the title fits, the abstract sounds right or an AI said yes.
- **Flagging a sound citation**, for example calling a paper misquoted because it cannot prove the word "often" by itself. The word is a matter for the sentence, not for that paper.

Write in the user's language, headings included. Keep quotations in the original.

Check when a paper starts to carry the argument, and again when the wording is stable before submission. If the user asks in between, check what they ask for.

**A sentence that changes after its check has not been checked.** Cutting it short, joining it with another, translating it or smoothing its style all count. Slips often enter this way, in sentences that were right in the version before. When there is an earlier check, compare the two versions first and start with the sentences that differ.

## Step 1. List the claims

Take the sentences that cite something, and the ones that should but do not. Split a sentence that makes two claims. If one sentence cites three papers, each paper gets its own row for the part it is meant to support. If the sentence also says "often" or "most", add one row for the sentence as a whole.

Sort each claim, because the kind decides what could settle it:

| Kind | Example | What settles it |
|---|---|---|
| About one source | "Halden (2014) found that..." | A passage in that source |
| About many sources | "Studies often...", "Most work assumes..." | Each paper's row: a passage showing that it is an example. The sentence's row: a review or a count. Two examples show that it happens, not how often |
| Absence or rank | "No study has...", "The closest work is..." | A logged search: where, which terms, which date. A notebook knows only the papers put into it |
| The user's own idea | A plan, an inference, an opinion | No passage. Check that readers can tell it from what the source found |
| The user's own number | "In my pilot, 22% of..." | The script and the data: which version, what was counted and **out of what**, and a new run. Not a citation, but readers trust it like one |
| Fact without a source | "Dropout exceeds 90%." | A source the user has to supply |

For claims about a benchmark, ML experiment, model release, public dataset or computational proxy, read `references/empirical-ai.md`. Keep a paper's observation separate from the user's inference about the assumptions behind it. Split “already solved” into the specific tests the sentence says were performed.

## Step 2. Find the passage

Work from **the sentence word for word, with the line before it**, and mark the part this source should support. A tidy paraphrase of the claim hides the very word that goes too far.

**With NotebookLM.** Read `references/notebooklm.md` before you upload a file, write a question or read an answer. It has the question to use and what to ask the user first.

**A second reader** can help with pivotal claims. Only with permission to share the material, give another AI the paper and the same question, without the first answer. Where the two differ, read the paper there. Where they agree, read it anyway. Details are in the same file.

**Without NotebookLM** (no access, no sign-in, or the user prefers not to upload), read the paper directly and say in the report that NotebookLM was not used. The check is just as valid, because Step 3 is what counts.

**Without the paper,** the claim is "Not checked". Do not fill the hole from the title, from memory or from what another paper says about it. Tell the user which file is needed. If they use NotebookLM, give them the question to paste.

## Step 3. Confirm it in the paper

1. Open the file and find the exact words. Line breaks, hyphens and ligatures can hide a match, so try a short run of distinctive words before you decide it is not there.
2. Read the text around it: the paragraph, any table it refers to, and the limitations if they touch the claim.
3. Ask whose claim it is. The authors tested it, they suggest or presume it, they bring many studies together in a review or meta-analysis, or they only repeat what one other paper found. Citing a review for what it brings together is fine. If they only repeat another paper, that paper is the one to read and cite.
4. **Read every experiment that touches the claim,** down to the last one. A paper is remembered for its first study, and a later one may point the other way. If one does, the sentence has to say so or claim less.
5. Note the page and a short search phrase copied from it. Say whether the page is the printed one or the page of the file, and whether the file is a preprint. Never guess a page number.

A quote that NotebookLM gave and you cannot find in the paper is not evidence. Say so.

**Snippet only:** record “[Abstract/Snippet only]” as access and “Not checked” as the verdict. Never reconstruct a quote, metric or page.

**Abstract only:** never give "Supported" on an abstract. Abstracts often leave out limits and results that did not work out. If it matches the claim, the verdict is "Abstract only".

## Step 4. Compare the sentence with the passage

| Look at | Typical slip |
|---|---|
| Content | A conclusion the authors did not draw |
| Scope | "in two datasets" becomes a statement about the whole field |
| Certainty | "may improve" becomes "improves" |
| Cause | "is associated with" becomes "leads to" |
| What was measured | "intended to return" becomes "returned" |
| Who took part | People who played customers, or simulated ones, become "customers" |
| Compared with what | The comparison group is missing, or is another one |
| Out of how many | "65% of those invited" becomes "65% of those who took part" |
| Tested or presumed | "presumably" becomes "shows" |
| Direction and size | "no significant difference" becomes "no effect". "Noise lowers the score" does not allow "ignoring noise costs nothing" |

Then look for what the sentence leaves out: that the study was on mice or on 12 people, a condition the authors attach, a main result that points the other way. Every word can match while the sentence still misleads.

Last, read the sentence as someone who has not seen the paper. What will they believe afterwards? If the authors would say "that is not what we found", it needs a change, even if each word can be defended.

## Step 5. Give a verdict

- **Supported:** the passage carries the sentence as written, and nothing that matters is left out.
- **Reword:** the source is right for this claim, but the sentence says more than it does, something slightly different, or leaves out a condition that changes what a reader would conclude. Give the smallest change.
- **Second-hand:** the paper only repeats another study. Name that study, to be read and cited instead.
- **Not in the source:** you read the relevant parts and the paper does not address it.
- **Contradicted:** the paper says otherwise.
- **Abstract only:** the abstract agrees, and the full text is still to be read.
- **Needs a source:** a fact with no citation.
- **Not checked:** no paper, unreadable pages, or a claim that needs a search. Say which.

For "Reword", name the word that goes too far or the condition that is missing. If you can name neither, the verdict is "Supported". AI reviewers like to suggest a little more precision every time. Refuse a change that makes the sentence longer or duller and not truer, and say why.

## Step 6. Check the reference itself

- **In the text and in the list:** does each citation lead to one entry in the reference list, with the same authors and year or the right number?
- **Details:** do authors, year, title, venue and DOI match the publisher's record?
- **Status today:** has a preprint been published since, and has the paper been corrected or retracted? A saved PDF cannot tell you this. Look it up.
- **Standing, if the user asks:** what kind of venue it is, and whether the text was peer reviewed. Give a ranking only from a list you have opened, with its year.

Mark what you could not look up as "Not checked".

An AI saying that a reference is fake needs checking as much as one saying that it is real. Open the DOI.

## Step 7. Report

```markdown
## Result
(how many claims, how many of each verdict, and the one that matters most)

## Fix first
| Sentence now | Smallest fix | Why, in one line |

## All claims
| # | Claim | Source | Passage (exact words) | Page and search phrase | Found with | Verdict |

## Not checked
(what is missing for each. For a missing paper: the file, and the question to paste if the user uses NotebookLM. For "no study has...": where to search and with which terms)
```

When source passages conflict, show both, flag what cannot be verified and avoid guessing which matches the actual run. For numerical claims include the table, row, column and relevant qualification in the passage or locator cell. Mark partial access and identify the sections inspected. Under "Found with", write NotebookLM, a second AI (which one), direct reading, or abstract only. Leave "Fix first" out if there is nothing to fix. Give problems with a reference (Step 6) a row in "Fix first".

If an AI proposed new wording, add a short table: what it proposed, taken or refused, why. If this is a repeat check, say which sentences changed since the last one and that the others were not read again.

If the user has a project folder, offer to save the report there, with the questions and answers copied word for word in a second file. That record lets a supervisor, or the user in a year, see how each claim was checked. If the user reads in NotebookLM, save the answers as notes there as well (`references/notebooklm.md`).

Do not edit the user's text unless they ask. When they accept a fix, or write their own, run Steps 2 to 5 again on the new sentence. A correction can overshoot the paper in the other direction, and it feels safe because it has just been corrected.

If a claim cannot be saved, offer a weaker claim or name the kind of source that would support it. Never offer a reference you have not checked.
