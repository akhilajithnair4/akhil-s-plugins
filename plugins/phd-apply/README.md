# phd-apply — a Claude plugin for PhD applications

Helps you study supervisors, review the literature with **real** citations,
tailor each application, and write essays in your own voice.

## How the pieces fit (the one idea to remember)

| Piece | What it is | Job in this plugin |
|---|---|---|
| **MCP server** (`servers/papers_server.py`) | Python program that gives Claude new *tools* | Hands: fetch real papers, abstracts, author lists from OpenAlex + arXiv |
| **Skills** (`skills/*/SKILL.md`) | Markdown instructions Claude loads when the topic comes up | Brain: *how* to research a professor, review literature, write an SOP, what never to claim |
| **Agent** (`agents/lit-scout.md`) | A helper Claude can send off to work in parallel | Researches one sub-topic while others run |
| **Manifest** (`.claude-plugin/plugin.json`) | Name tag | Makes the folder one installable plugin |

Without the server, Claude cites papers from memory (sometimes wrong).
Without the skills, Claude has paper data but writes generic, AI-sounding essays.
You need both.

```
phd-apply/
├── .claude-plugin/plugin.json      <- manifest
├── .mcp.json                       <- tells Claude how to start the server
├── servers/papers_server.py        <- 5 tools
├── skills/
│   ├── professor-research/SKILL.md
│   ├── literature-review/SKILL.md
│   ├── essay-writer/SKILL.md
│   │   └── references/
│   │       ├── akhil-background.md <- the ONLY facts essays may use
│   │       └── voice-guide.md      <- paste your own writing here
│   └── tailor-application/SKILL.md
└── agents/lit-scout.md
```

## Step 1 — Open in VS Code and install `uv`

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
`uv` reads the dependency list at the top of `papers_server.py` and installs
`mcp` + `httpx` on the fly, so no virtualenv to manage.

## Step 2 — Test the server by itself

```bash
uv run mcp dev servers/papers_server.py
```
This opens the MCP Inspector in your browser. Click **Tools → find_researcher**,
type `Dan Alistarh` / `ISTA`, run it. Copy the `author_id`, run
`researcher_papers` with it. If you see his recent papers, the server works.

> Note: this uses MCP Python SDK **2.x** (`MCPServer`). Tutorials that say
> `from mcp.server.fastmcp import FastMCP` are for 1.x.

## Step 3 — Fill in your two reference files

1. `skills/essay-writer/references/akhil-background.md` — check every line, fill the
   "Not yet (do NOT claim)" section.
2. `skills/essay-writer/references/voice-guide.md` — paste 2–3 paragraphs **you** wrote.
   This is the single biggest thing that makes drafts sound like you.

## Step 4 — Test the whole plugin in Claude Code (VS Code terminal)

```bash
claude --plugin-dir ./phd-apply
```
Then try:
- `/phd-apply:professor-research Dan Alistarh at ISTA`
- `/phd-apply:literature-review sparsity and quantization for LLM inference`

Check: did it call the `papers` tools? Are all citations real links? Edit a
SKILL.md, restart, try again. This edit-test loop is where the quality comes from.

## Step 5 — Put it in Claude Desktop

1. Zip the **folder** (so the zip contains `phd-apply/.claude-plugin/...`).
2. Claude Desktop → **Plugins** in the sidebar → **Add → Upload plugin** → pick the zip.
3. Turn it on. In a chat, type `/` to pick a skill, or just ask
   ("research Dan Alistarh's lab for my ISTA application").

What loads where:
- **Skills**: everywhere (web, desktop, mobile chat, Claude Code).
- **The local `papers` server and the agent**: in desktop tasks that run on your
  computer and in Claude Code. Plain chat skips local servers — there the skills
  still work using Claude's built-in web search.
- An uploaded plugin also syncs into Claude Code on your account.

Updating: bump `version` in `plugin.json`, re-zip, upload again.
Sharing / versioning later: push to GitHub with a `.claude-plugin/marketplace.json`
and use **Add → Add marketplace** instead of uploading zips.

## Step 6 — A real workflow (ISTA, deadline 8 Jan 2027)

1. "Research Dan Alistarh's lab for an ISTA PhD application" → `professor-research`
2. "Do a literature review on post-training quantization and sparsity for LLM inference" → `literature-review` (saves `literature/…md`)
3. "Tailor my application to the ISTA 2027 call: <paste link>" → `tailor-application`
4. "Write the ISTA statement of purpose, 1000 words" → `essay-writer`
5. You read the "claims to check" list it gives you, edit, and submit yourself.

## Ideas for v2
- `save_note` / `list_notes` tools that keep per-program folders (`applications/ista/…`).
- Semantic Scholar tool for citation graphs ("who cites this paper?").
- A hook that blocks any draft containing a citation not found in `literature/`.
- Publish to GitHub — doubles as the open-source MCP + skills project for your portfolio.
