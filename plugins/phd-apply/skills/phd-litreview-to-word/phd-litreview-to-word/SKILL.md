---
name: phd-litreview-to-word
description: Save a PhD literature review from the literature folder as a formatted Word (.docx) file with headings, citations and a clickable reference list.
---

# Save a literature review as Word

Turns a saved literature review into a readable Word document. It changes the format only. It never adds, removes or changes papers or claims.

## 1. Find the review

- Use `literature/<topic>.md`. If several match, ask once which one.
- If the review is only in the chat, save it first as `literature/<topic>.md`.

## 2. Check the citations before building

- Every in-text citation must have an entry in the reference list, and every reference must be cited at least once. List any mismatch for Akhil instead of fixing it by guessing.
- Do not add a paper that is not already in the file.

## 3. Build the .docx

Load the `docx` skill (anthropic-skills:docx) with the Skill tool and build with it.

Layout:
- A4, 2.5 cm margins, Calibri 11 pt, line spacing 1.15, 6 pt after paragraphs
- Title block: "Literature Review: <Topic>", then "Akhil Ajith Nair", then the date (Month YYYY)
- Use real Word heading styles (Heading 1 for main themes, Heading 2 for sub-topics) so the navigation pane works
- Keep the review's own structure: overview, themes, open problems / gaps, how it links to Akhil's proposed research
- In-text citations as (Author et al., Year)
- A comparison table if the Markdown has one: header row bold and shaded, fits the page width
- "References" at the end: one entry per paper - Authors, *Title*, Venue, Year - with the arXiv or DOI link as a clickable hyperlink. Sort alphabetically by first author.
- Page numbers in the footer

## 4. File name and location

- Name: `Literature_Review_<Topic>.docx`, e.g. `Literature_Review_LLM_Quantization.docx`. Letters, digits, `_` and `-` only.
- Save next to the Markdown in `literature/`. If it was made for one program, also copy it to `applications/<program>/final/`.
- If a folder on Akhil's computer is connected, also write it there. Otherwise send it with SendUserFile.

## 5. Check before handing over

- Convert to PDF (LibreOffice) and look at the pages: headings, table and references render correctly.
- Number of references in the .docx equals the number in the Markdown.
- Links open the right paper (spot-check three).

Tell Akhil: file name, page count, number of papers, and any citation mismatches found in step 2.
