---
name: professor-research
description: Research a PhD supervisor, lab or program before applying - recent papers, research themes, open problems, and where Akhil's experience fits. Use when the user names a professor, lab, or PhD program, or asks "who should I work with".
---

# Professor / lab research

Goal: a one-page brief Akhil can use to write a sharp, specific application.

## Steps

1. **Identify the person.** Call `find_researcher` with the name and an institution hint.
   If several people match, pick by institution and topics; if still unclear, ask.
2. **Pull their work.**
   - `researcher_papers` with `sort="recent"`, `from_year` = 3 years ago, limit 20.
   - `researcher_papers` with `sort="citations"`, limit 10 (their foundational work).
3. **Read before summarising.** For the 4-6 papers most relevant to Akhil's
   interests (inference, ML systems, quantization, sparsity, distributed / GPU work),
   call `get_paper` to read the abstract. Do not describe a paper you have not opened.
4. **Check the lab and program pages** with web search: current students, open PhD
   calls, deadlines, required documents, funding. Deadlines come only from the
   official program page.
5. **Find the overlap.** Read `../essay-writer/references/akhil-background.md` and map each research
   theme to concrete things Akhil has built (vLLM serving, Kubernetes deployments,
   BERT fine-tuning, multi-agent systems, VectorlessRAG). Be honest about gaps.

## Output format

- **Who:** name, position, institution, h-index, 1-line summary.
- **Research themes (3-5):** each with 1-2 real papers (title, year, link).
- **Recent direction:** what they moved toward in the last 2 years.
- **Open questions** in their work that Akhil could plausibly work on.
- **Fit map:** theme -> Akhil's matching experience -> gap to address.
- **Practical:** deadline, documents required, funding, application link.
- **Sources:** every paper and page used.

## Rules

- Every paper named must come from a tool result in this session. Never cite from memory.
- Mark anything unverified as "(unverified)".
