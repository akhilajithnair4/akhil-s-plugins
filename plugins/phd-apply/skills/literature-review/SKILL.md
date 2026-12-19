---
name: literature-review
description: Study the existing literature on a research topic and write a short, accurate review with real citations - for research proposals, statements of purpose, or understanding a field. Use when the user asks what has been done on a topic, for related work, or for a literature review.
---

# Literature review

Goal: a short map of a field that Akhil can trust and cite, written in plain language.

## Steps

1. **Scope.** Restate the question in one line. Pick 3-5 search angles
   (e.g. for "efficient LLM inference": quantization, KV-cache compression,
   speculative decoding, sparsity, serving systems).
2. **Search wide.** For each angle:
   - `search_papers` with `sort="citations"` -> the foundational papers.
   - `search_papers` with `sort="recent"`, `from_year` = 2 years ago -> current work.
   - `search_arxiv` -> last few months.
3. **Read narrow.** Pick 10-20 papers that matter most. Call `get_paper` on each
   and read the abstract. Drop papers that turn out to be off-topic.
4. **Organise by idea, not by paper.** Group into 3-5 themes. For each theme:
   what problem, main approaches, what works, what is still open.
5. **Find the gap.** End with 2-3 open problems, each tied to the papers that leave
   it open. This is what a research proposal builds on.

## Output format

- Plain-language summary (5 lines) first.
- Themes, each with in-text citations like (Frantar et al., 2023).
- "Open problems" section.
- Reference list: Authors, Title, Venue, Year, DOI/URL - only papers you opened.
- Save as `literature/<topic>.md` when working in a folder.

## Rules

- **No claim without a source.** Every factual claim about research (a result, a number, a trend, "X outperforms Y") must be backed by a paper opened with `get_paper` in this session. If no source is found, leave the claim out completely - do not write it with a flag like "[needs source]", do not soften it into "some work suggests", and do not cite from memory. Rewrite the sentence around what the sources do support, or drop it.
- Do not overstate: "the abstract reports X" rather than "X is proven".
- Prefer explaining with a concrete example over jargon.
