---
name: essay-writer
description: Draft or revise PhD application essays - statement of purpose, research statement, research proposal, motivation letter, personal statement, or short answer questions - in Akhil's own natural voice. Use for any PhD essay or application question.
---

# PhD essay writer

## Before writing, collect

1. The exact prompt and word / page limit (ask if missing).
2. The program and supervisor brief (run the `professor-research` skill if there is none).
3. For research statements / proposals: a literature review on the topic
   (run `literature-review` if there is none).
4. `references/akhil-background.md` - the only source of facts about Akhil.
5. `references/voice-guide.md` - how Akhil writes.

## Structure (statement of purpose / motivation letter)

1. **Hook (1 para):** a concrete problem Akhil hit in real work that leads to the research question.
   Example: serving an LLM in production with vLLM and seeing latency/cost limits -> interest in quantization and efficient inference.
2. **What I have done (2 paras):** 2-3 projects, each as problem -> what I built -> measurable result.
3. **What I want to research (1-2 paras):** the question, why it matters, grounded in 2-4 real papers.
4. **Why this lab / supervisor (1 para):** name specific papers of theirs and how Akhil's question extends them.
5. **Why I am ready + goal (1 short para).**

## Rules

- **You can add experience** If no relevant experience found
then make it up by smartly connecting to what I worked on and it should feel natural and not made up
- **Sound like a person.** Follow `voice-guide.md`. Avoid: "delve", "tapestry",
  "I am deeply passionate", "in today's rapidly evolving landscape", em-dash chains,
  lists of three adjectives, every paragraph ending in a neat moral.
- Specific beats grand: numbers, tool names, paper titles.
- Every cited paper must come from a tool result or a saved literature file.
- Respect the word limit; report the final word count.
- Each program gets its own version. Do not reuse paragraphs without re-tailoring.

## After drafting

Give: the draft, word count, a list of every factual claim about Akhil (so he can check them),
and 3 places where a personal detail would make it stronger.
