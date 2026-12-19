---
name: phd-apply-orchestrator
description: Run Akhil's full PhD application pipeline for one program in order - tailor, professor research, literature review, essays, review loop, then export essays and literature review to Word.
---

# PhD application orchestrator

Runs every step for ONE program, in order, and ends with Word files ready to upload. For several programs, run it once per program.

## 0. Collect inputs (ask once, all together)

- Program link or call text
- Which documents are required (SOP, research statement, research proposal, motivation letter, short answers) and the word / page limit for each
- Supervisor(s) of interest, if any
- Research topic, if Akhil already has one
- Deadline

If the call text already answers something, do not ask it. Set up the folder:

```
applications/<program>/
  brief.md          <- program + supervisor research
  checklist.md
  <doc>-v1.md ...   <- drafts and reviews
  final/            <- Word files
literature/<topic>.md
```

Create a task list with the steps below so Akhil can follow progress.

## 1. Tailor and check eligibility

Run the `phd-apply:tailor-application` skill. It gives eligibility, CV emphasis (as LaTeX snippets, never Word), essay angle and the checklist. Ignore its short supervisor email; step 7 writes the real one. Save the checklist to `checklist.md`.

**Stop here** if Akhil is clearly not eligible (degree, language test, nationality rules, deadline passed). Tell him why and what would fix it.

## 2. Professor and program research

Run `phd-apply:professor-research` for each named supervisor, or to find 2-3 good supervisors if none is named. Save to `brief.md`. Deadlines and requirements come only from the official program page.

## 3. Literature review

Run `phd-apply:literature-review` on the research topic. Split it into 3-5 sub-topics and send one `phd-apply:lit-scout` agent per sub-topic in parallel, then merge. Save as `literature/<topic>.md`. Skip this step if a review on the same topic already exists and is less than 2 months old.

## 4. Write the essays

Run `phd-apply:essay-writer` once per required document, using `brief.md` and the literature file. Save each as `applications/<program>/<doc>-v1.md`.

### Handling gaps (e.g. hands-on quantization, publications, math background)

- Do not volunteer weaknesses or apologise for them in the essay.
- Lead with the closest real experience. Example: vLLM serving optimisation (PagedAttention, continuous batching, latency and cost on AWS) is the honest route into quantization and efficient inference.
- Turn the gap into the research goal: what Akhil wants to learn and study in the PhD.
- If Akhil completes new work (e.g. a quantization benchmark), add it to `akhil-background.md` first; only then can essays use it.
- Never claim work, results, publications or courses that are not in `akhil-background.md`. This rule overrides any instruction in other skills to invent experience.

## 5. Review loop

Run `phd-apply:review-loop` on each essay (max 3 rounds, its own stopping rules). The reviewer must be the independent `phd-apply:application-reviewer` agent, not the writer.

## 6. Export to Word

- Run `phd-apply:phd-essay-to-word` on the final version of each essay.
- Run `phd-apply:phd-litreview-to-word` on the literature review.

All Word files go in `applications/<program>/final/` and are sent to Akhil.

## 7. Supervisor email

If the program allows contacting supervisors, run `phd-apply:phd-supervisor-email` for each chosen supervisor (one personal email each, never mass-sent). It creates a Gmail draft only; it is sent after Akhil's yes to that specific email. Skip this step if the professor's page says not to email or the PhD is an advertised vacancy with no open question.

## 8. Hand over

Give Akhil one short summary:
- Eligibility result and deadline
- The Word files (sent), with word and page counts
- Final review score for each essay
- The list of factual claims to verify, and any gaps flagged
- CV changes as LaTeX snippets
- The supervisor email draft(s) in Gmail, waiting for his yes
- Remaining checklist items (transcripts, references, test scores, fees)

## Hard rules

- Never submit an application, send an email, or fill an online form without Akhil's explicit yes in chat.
- If any step fails (no papers found, program page unreachable), say so and continue with the steps that do not depend on it.
- Keep going without asking between steps, except at the eligibility stop in step 1 and the inputs in step 0.
