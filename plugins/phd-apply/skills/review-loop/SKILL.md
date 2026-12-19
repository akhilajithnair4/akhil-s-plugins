---
name: review-loop
description: Review, score and improve a PhD application draft (SOP, research statement, research proposal, motivation letter) in at most 3 rounds, with an independent reviewer and strict stopping rules. Use when the user asks to review, score, polish, or "make the best version" of an application draft.
---


# Review loop

Goal: the strongest TRUE version of a draft in as few rounds as possible - not endless polishing.

## Before starting

Confirm you have: the draft, the program call (with word limit and criteria),
`../essay-writer/references/akhil-background.md`, and the literature file if the draft cites research.
Save the draft as `applications/<program>/<doc>-v1.md` if it is not already saved.

## The loop (max 3 rounds)

For round n = 1, 2, 3:

1. **Review.** Send the `application-reviewer` agent the file paths (draft vN, call,
   background, literature, supervisor brief). It must not see this conversation.
   - If agents are not available on this surface, do the review yourself in a separate
     step: re-read only those files, follow `agents/application-reviewer.md` exactly,
     and do not defend the draft.
2. **Save the review** as `applications/<program>/<doc>-v{n}-review.md`.
3. **Decide whether to stop** (check in this order):
   - Hard checks FAIL -> next revision fixes ONLY the failing items.
   - n = 3 -> stop.
   - n > 1 and the overall score rose by less than 1.0 from the previous round -> stop.
   - Overall >= 8.5 and hard checks PASS -> stop.
4. **Revise.** Apply the reviewer's TOP 3 FIXES only. Keep everything else as it is.
   Save as `<doc>-v{n+1}.md`.
5. **Guard the revision.** If the new version breaks a hard check that the previous
   version passed, throw it away and keep the previous version as the final one.

## Revision rules

- Change only what a fix asks for. Do not rewrite whole paragraphs "for flow".
- Keep Akhil's own sentences and specific details; never trade a concrete detail for smoother wording.
- No new claims about research without a paper in the literature file. If none, leave the claim out.
- Stay within the word limit.

## Final output to Akhil

1. The final version (file path + full text).
2. Score history, e.g. `v1 6.2 -> v2 7.4 -> v3 7.7 (stopped: gain < 1.0)`.
3. What changed in each round (one line each).
4. **Only you can fix:** the reviewer's list of missing facts or personal details.
5. A reminder that he reads and approves the final text himself before submitting.

## Scope

Use this for application essays and proposals. For Akhil's research papers, run only
the review (step 1) and return the critique - do not revise or rewrite the paper.
