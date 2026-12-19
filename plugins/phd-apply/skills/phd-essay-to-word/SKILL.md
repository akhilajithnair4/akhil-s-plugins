---
name: phd-essay-to-word
description: Save a finished PhD application essay (SOP, research statement, research proposal, motivation letter, personal statement) as a clean Word (.docx) file ready to upload.
---

# Save a PhD essay as Word

Turns the final version of an essay into a Word file Akhil can upload to a portal. It changes the format only, never the wording.

## 1. Find the right draft

- Look in `applications/<program>/` for the highest version of the document, e.g. `sop-v3.md` beats `sop-v2.md`. Ignore `*-review.md` files.
- If the essay only exists in the chat, save it first as `applications/<program>/<doc>-final.md`.
- If it is unclear which program or document is meant, ask once.

## 2. Clean the text

Keep only the essay itself. Remove:
- the word count line, the list of factual claims, the "3 places to add a personal detail" notes, reviewer comments
- Markdown symbols (`#`, `**`, `_`, `>`), and any placeholder such as `[TODO]`, `[add detail]`, `XX`

If a placeholder is still in the text, do not build the file. Tell Akhil which line needs his input.

## 3. Build the .docx

Load the `docx` skill (anthropic-skills:docx) with the Skill tool and build with it.

Layout, unless the program asks for something else:
- A4, 2.5 cm margins
- Body: Calibri 11 pt (or Times New Roman 12 pt if the program asks for it), line spacing 1.15, 6 pt after each paragraph, no first-line indent, left aligned
- Top of page 1: **Akhil Ajith Nair** (bold, 14 pt), then one line: akhilajith7571@gmail.com · github.com/akhilajithnair4
- Then the title in bold 13 pt: `<Document type> - <Program / University>`, e.g. "Statement of Purpose - ISTA PhD in Computer Science"
- If a supervisor is named, add a line: "Proposed supervisor: Prof. <Name>"
- Page numbers in the footer, centred
- Paper titles in italics; any reference list at the end under a "References" heading
- No headings inside the essay unless the program's template uses them

Follow the program's own rules first: page limit, font, required headings, file naming, PDF only.

## 4. File name and location

- Name: `Akhil_Nair_<Program>_<Doc>.docx`, e.g. `Akhil_Nair_ISTA_SOP.docx`. Letters, digits, `_` and `-` only.
- Save in `applications/<program>/final/`.
- If a folder on Akhil's computer is connected, also write it there. Otherwise send it with SendUserFile.

## 5. Check before handing over

- Convert to PDF (LibreOffice) and look at the pages: no overflow, layout looks right.
- Page count and word count are within the program's limit. Report both.
- The text matches the final draft word for word (compare the extracted text to the cleaned Markdown).
- If the program wants a PDF upload, send the PDF too.

Tell Akhil: file name, word count, page count, and anything he still needs to fill in.
