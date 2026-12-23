# Using NotebookLM (Gemini Notebook) to find passages

NotebookLM answers from the files in a notebook and links each statement to a passage. That makes it good at finding where a paper talks about something. It does not make the answer right.

## Set up the notebook

- Use one notebook per piece of writing, with the full text of the cited papers. A free account takes 50 sources per notebook, so split a longer list by section.
- Start each file name with its number in the reference list and the first author. Sources may be grouped by topic on their own, so find a paper by its name and not by its place in the list.
- Prefer the published version. If only a preprint or an abstract is available, put that in the file name.
- After uploading, open one or two sources and check that the text is readable. Scanned pages, tables, figures and appendices may be missing.
- Uploading sends the file to Google. Tell the user which files would go into which notebook and get a yes before uploading. Upload only what the user has the right to share. Leave out unpublished work by other people, papers under review and participant data, unless the user says they are allowed to share them.

## Ask

One claim, one source selected, one question. Turn off all other sources first, and keep web search and research features off, or the answer may mix in other texts.

Make the claim stand on its own: replace "it" and "their method" with names, and leave out words such as "often" or "most" that one paper cannot settle.

```
Source: [authors, year, exact title]
Claim to check: "[the claim, complete in itself]"

Use only the selected source. Do not guess, and do not shorten quotes with "...".
1. Quote word for word the passages that support, limit or contradict this claim, with exact numbers. Give the page, section or table for each.
2. For each passage, say whether the authors tested it, suggest it, bring together many studies, or repeat another paper.
3. Say what it rests on: sample, setting and measure, or the argument if the paper has no data.
4. List any condition or limitation the authors attach to it.
5. If the source does not deal with the claim, write NOT FOUND, then quote the closest passage, if there is one.
Keep quotations in the original language.
```

Add one or two factual questions when the claim turns on a detail, such as "Were the participants told the goal before they started?" They work better than asking about the claim in general.

Do not ask "Is this citation correct?" or for a verdict. The answer tends to be "partly", often only because one paper cannot prove a word such as "often". That says nothing about the citation.

Do not ask about absence ("has anyone studied...?") and treat the answer as proof. The notebook covers the papers in it and nothing else.

## Read the answer

- Follow the number after each statement to the passage it links to. Check that it belongs to the right paper and says what the answer says.
- Copy a short run of distinctive words, then find them in the paper itself (Step 3 of the skill). Page numbers in the answer may be missing or wrong, so take the page from the file.
- "NOT FOUND" means that NotebookLM did not find it. The closest passage often shows what went wrong, such as another measure or another group. Before you write "Not in the source", check that the right version was selected and look in the tables, appendix and any page that did not load.
- Treat dots in the middle of a quote with care. The words left out may be the condition that matters.

## Who runs it

- **You can control a browser:** open the user's notebook where they are signed in. If a sign-in page appears, ask them to sign in themselves. Select one source, send the question, wait for the full answer and copy it word for word.
- **You cannot:** give the user the finished questions, one block for each claim, with the source to select. Ask them to paste the answers back with the quotes intact.

Report only what NotebookLM really returned. If a question was not run, the claim was not checked with NotebookLM.
