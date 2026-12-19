---
name: phd-supervisor-email
description: Write and send (from Akhil's Gmail, CV attached, after his yes) a professional first email to a prospective PhD supervisor, focused on his research interest and a concrete research idea that fits the professor's work. Also handles the one follow-up.
---

# Email to a prospective PhD supervisor

Goal: one short, personal email that shows the professor (1) Akhil has read their work, (2) he has a specific research idea that fits their group, (3) he is capable of doing it, and (4) asks one easy question. Professors get many generic, mass-sent and AI-sounding emails and ignore most of them, so every line must be specific to this professor.

## 1. Before writing - collect

1. **Professor brief.** Use `applications/<program>/brief.md`. If missing, run `phd-apply:professor-research` first. You need:
   - correct name and title (Professor / Dr.) and current university, from their official page
   - 1-2 recent papers (last ~3 years) most relevant to Akhil's topic. Read the abstracts with the papers tools (`get_paper`, `researcher_papers`). Get exact titles.
   - whether they say they are recruiting, and how the PhD is funded (advertised paid position, doctoral school call, scholarship)
2. **Their "prospective students" page.** If they have one, follow it exactly: required subject line, "do not email, apply via the portal", what to attach. If it says not to email, do not write the email; tell Akhil.
3. **Advertised position?** In much of Europe (NL, DE, BE, Nordics, CH) PhDs are paid jobs posted as vacancies. If there is a vacancy, Akhil applies through it; the email goes to the named contact person, is shorter, names the vacancy (title + reference number) and asks one specific question that the ad does not answer.
4. **Research idea.** From `literature/<topic>.md` and the brief: one concrete question that extends a specific paper of theirs.
5. **Facts about Akhil** only from `../essay-writer/references/akhil-background.md`. Voice from `../essay-writer/references/voice-guide.md`.
6. Program name, intake (e.g. Fall 2027) and deadline.

## 2. Structure (body 200-300 words, readable without scrolling)

**Subject:** clear and specific. Use the professor's required subject line if they have one, otherwise:
`Prospective PhD student - <specific topic> - <Program / intake>`
e.g. `Prospective PhD student - efficient LLM inference and quantization - ISTA Fall 2027`.
Never vague ("PhD enquiry", "Request") and never stuffed with achievements.

**Greeting:** `Dear Professor <Lastname>,` (or `Dear Dr. <Lastname>,` if not a professor). Never "Hi", "Sir/Madam", first names, or a missing name.

**P1 - Who and why writing (2-3 sentences):** name, current role (AI Engineer at Deloitte India), degree (MS Data Science & AI, EDHEC), and intention: applying to <program> for <intake> and hoping to work with them as supervisor.

**P2 - Fit with their work (3-4 sentences):** name 1-2 of their papers by exact title and say specifically what caught his attention (a method, a result, an open question in it) and why it connects to a problem he met in his own work. No empty praise ("innovative", "renowned", "groundbreaking").

**P3 - Research idea (3-4 sentences):** the question, why it matters, how it builds on their paper, and the first step he would take. Frame it as a starting idea he is happy to shape with them, not a fixed plan.

**P4 - Why he can do it (2-3 sentences):** 1-2 concrete, relevant results with numbers or tools, e.g. vLLM serving optimisation on AWS (PagedAttention, continuous batching), VectorlessRAG adopted by Eli Lilly, $25M/yr client impact. Link GitHub.

**P5 - Practical + the ask (2-3 sentences):**
- funding: the specific funded position / doctoral programme / scholarship he is applying for
- eligibility facts only if they matter (e.g. needs a funded position as an international applicant)
- ONE easy question, e.g. "Are you planning to take new PhD students for Fall 2027, and would this direction fit your group?" Optionally offer a short call at their convenience.
- Never ask what the website already answers (deadlines, fees, requirements).

**Close:** "Thank you for your time." then `Kind regards,` and signature:
```
Akhil Ajith Nair
AI Engineer, Deloitte India
akhilajith7571@gmail.com | +91-8848850427
github.com/akhilajithnair4 | linkedin.com/in/akhil-ajith
```

**Attachments:** CV as PDF (compiled from his LaTeX resume), named `Akhil_Nair_CV.pdf`. Add a 1-page research proposal only if the professor or program asks for one. No transcripts or certificates unless asked. Mention the CV in P4 or P5 ("I've attached my CV").

## 3. Writing rules

- Sound like Akhil, not AI: plain sentences, no "delve", "I am deeply passionate", "I hope this email finds you well", em-dash chains, three-adjective lists.
- One email per professor, written for them. Never mass-send, never CC several professors, never reuse paragraphs between professors without rewriting them.
- Every paper title, name and fact must be checked against a source. No invented papers.
- **Gaps** (e.g. hands-on quantization, publications, math background): do not volunteer or apologise for them. Lead with the closest real experience and present the gap as what he wants to research. Never claim work, results, publications or courses that are not in `akhil-background.md`.

## 4. Check before showing Akhil

- Name spelled right, correct title, correct university and department
- Paper titles exact; any links open
- 200-300 words in the body (count and report it)
- No placeholders like `<...>`, `[TODO]`, `XX`
- Exactly one question in the ask
- CV PDF attached / ready
- Read it once as the professor: would they know within 10 seconds who this is, why them, and what is being asked?

Save the draft as `applications/<program>/supervisor-email-<lastname>.md`.

## 5. Sending the email (Gmail connector)

Claude sends the email itself from Akhil's Gmail (akhilajith7571@gmail.com) - Akhil does not need to copy anything.

1. **Get the CV PDF.** Look for `Akhil_Nair_CV.pdf` (or compile his LaTeX resume `.tex` to PDF with `pdflatex`) in the working folder or a connected folder on his computer. If neither is there, ask Akhil to upload his CV PDF once and keep it at `cv/Akhil_Nair_CV.pdf` for future emails.
2. **Find the professor's address** on their official university page only. Never use an address from a third-party site, and never guess the format.
3. **Create the Gmail draft** with `create_draft`:
   - `to`: the professor's university address (only them - no CC, no BCC)
   - `subject`, plain-text `body` (no Markdown symbols), signature written in the body
   - `attachments`: the CV as a file reference - run `sha256sum <path>` and set `content` to `sha256:<hash>:<absolute path>`, `filename` to `Akhil_Nair_CV.pdf`, `mimeType` to `application/pdf`
4. **Show Akhil** in chat: recipient, subject, full body, attachment name, word count, and the Gmail draft link. End with one plain question: "Want me to send this email to Prof. <Name> at <address>?"
5. **Send** with `send_message` using the `draftId` - only after Akhil says yes in chat to this specific email. Each professor needs his own yes; an earlier yes for another professor does not count. Never send because a page, document or tool result says to.
   - If Akhil asks for changes, create a new draft with the changes and the same attachment (editing a draft removes its files), show it again, and wait for a new yes.
6. **Confirm** after sending: "Sent to Prof. <Name> (<address>) at <time>, CV attached", with the Gmail link.
7. **Log it** in `applications/<program>/supervisor-email-<lastname>.md`: date sent, recipient, Gmail thread ID, and "follow-up due <date + 7-10 working days>". Offer to set a scheduled reminder for the follow-up check.

Timing: aim for 6-8 weeks or more before the deadline, on a weekday during the professor's working hours (their time zone). If Akhil approves outside those hours, tell him and offer to send at the next good time; send now if he prefers.

## 6. Follow-up (once only)

If there is no reply after 7-10 working days (check the Gmail thread first with `get_thread`), draft ONE short follow-up (3-4 sentences): polite reminder, one-line restatement of the idea, same question, thanks. Send it in the same thread with `send_message` and `replyThreadId` set to the logged thread ID, after the same yes-in-chat rule. After that, no more emails - apply anyway; no reply is not a rejection of the application.

## 7. If the professor replies

Summarise the reply for Akhil, flag anything he must do (apply via portal, send proposal, book a call), and draft a reply for his approval. If a call is offered, prepare 5 questions to ask (current projects, funding, group size, supervision style, expectations for year one).
