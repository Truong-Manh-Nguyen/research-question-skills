# Using NotebookLM (Gemini Notebook) to find passages

NotebookLM answers from the files in a notebook and links each statement to a passage. That makes it good at finding where a paper talks about something. It does not make the answer right.

- [Set up the notebook](#set-up-the-notebook)
- [Ask](#ask)
- [Read the answer](#read-the-answer)
- [A second reader](#a-second-reader)
- [Keep the answers in the notebook](#keep-the-answers-in-the-notebook)
- [Who runs it](#who-runs-it)

## Set up the notebook

- Use one notebook per piece of writing, with the full text of the cited papers. A free account takes 50 sources per notebook, so split a longer list by section.
- Start each file name with its number in the reference list and the first author. Sources may be grouped by topic on their own, so find a paper by its name and not by its place in the list.
- Prefer the published version. If only a preprint or an abstract is available, put that in the file name.
- After uploading, open one or two sources and check that the text is readable. Scanned pages, tables, figures and appendices may be missing.
- Uploading sends the file to Google. Tell the user which files would go into which notebook and get a yes before uploading. Upload only what the user has the right to share. Leave out unpublished work by other people, papers under review and participant data, unless the user says they are allowed to share them.

## Ask

One claim, one source selected, one question. Turn off all other sources first, and keep web search and research features off, or the answer may mix in other texts.

Send the sentence word for word, and next to it the part this source should support. Make that part stand on its own: replace "it" and "their method" with names, and leave out words such as "often" or "most" that one paper cannot settle.

```
Source: [authors, year, exact title]
The line before: "[one sentence of context]"
My sentence, word for word: "[...]"
The part this source should support: "[the claim, complete in itself]"

Use only the selected source. Do not guess, and do not shorten quotes with "...".
1. Quote word for word every passage that supports, limits or contradicts that part, with exact numbers. Go through all experiments, the tables, the discussion and the limitations. Give the page, section or table for each.
2. For each passage, say whether the authors tested it, suggest or presume it, bring together many studies, or repeat another paper.
3. Say what it rests on: sample, setting, measure, comparison and out of how many, or the argument if the paper has no data.
4. List any condition or limitation the authors attach to it.
5. What would a reader who has not seen the paper take my sentence to mean? Where does that go further than the passages?
6. If the source does not deal with the claim, write NOT FOUND, then quote the closest passage, if there is one.
Keep quotations in the original language.
```

Add one or two factual questions when the claim turns on a detail, such as "Were the participants told the goal before they started?" They work better than asking about the claim in general.

For a sentence that matters, also ask for wording:

```
7. Rewrite my sentence twice: (a) the smallest change that makes it accurate, (b) as you would write it for [a PhD application, a journal article], in plain English and no longer than mine.
```

Its wording is a suggestion. It has the same status as its verdict: check it against the passage before anyone uses it.

To find out whether a paper was understood correctly, start with an open question ("What did each experiment change, measure and find?") and only then ask about the claim. An open question brings up results that nobody thought to ask about.

Do not ask "Is this citation correct?" or for a verdict. The answer tends to be "partly", often only because one paper cannot prove a word such as "often". That says nothing about the citation.

Do not ask about absence ("has anyone studied...?") and treat the answer as proof. The notebook covers the papers in it and nothing else.

## Read the answer

- Follow the number after each statement to the passage it links to. Check that it belongs to the right paper and says what the answer says.
- Copy a short run of distinctive words, then find them in the paper itself (Step 3 of the skill). Page numbers in the answer may be missing or wrong, so take the page from the file.
- "NOT FOUND" means that NotebookLM did not find it. The closest passage often shows what went wrong, such as another measure or another group. Before you write "Not in the source", check that the right version was selected and look in the tables, appendix and any page that did not load.
- Treat dots in the middle of a quote with care. The words left out may be the condition that matters.
- Looking up quotes with a script saves time with many papers. Let it treat curly and straight quotation marks, dashes and line-break hyphens as the same.

## A second reader

Another AI that is given the paper (Gemini, ChatGPT or Claude, at a high thinking level) often catches a different slip. In one real check it found that the third experiment of a key paper went against the sentence, after NotebookLM and the first checker had both missed it. It also asks for changes that are not needed, so the paper still decides.

- One conversation per paper, with the file attached, the same question, and "use only this file, no web search".
- Do not show it the first answer. It would mostly agree.
- Attaching the file sends it to another company, so ask first, as for NotebookLM.
- Report to the user, per sentence, what you took from each AI, what you refused, and why.
- After the edits, ask again about every sentence that changed. Corrections are new sentences.

## Keep the answers in the notebook

Some users want to read the check where the papers are. Then:

- Finish all questions first. A saved note may be ticked as a source, and later answers would then quote your own notes.
- Save each answer as a note. Give it a title that starts with the number of the claim or source and ends with the verdict, for example "07 Moreau 2021, reword". Notes sort by title.
- Add a note "00" that says what the numbers and verdicts mean and lists what is still open. For a repeat check, put "old sentence" or "new sentence" in the title.
- A saved answer keeps the numbers that jump to the passage, but it cannot be edited. Put your own conclusion in a note of its own.

## Who runs it

- **You can control a browser:** open the user's notebook where they are signed in. If a sign-in page appears, ask them to sign in themselves. Select one source, send the question, wait for the full answer and copy it word for word.
- **You cannot:** give the user the finished questions, one block for each claim, with the source to select. Ask them to paste the answers back with the quotes intact.

Report only what NotebookLM really returned. If a question was not run, the claim was not checked with NotebookLM.
