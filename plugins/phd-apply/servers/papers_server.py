# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp[cli]>=2.0", "httpx>=0.27", "truststore>=0.9"]
# ///
"""
papers MCP server for the phd-apply plugin.

Gives Claude REAL paper data (titles, authors, years, abstracts, DOIs, links)
from OpenAlex and arXiv, so essays and literature reviews cite papers that
actually exist instead of half-remembered ones.

Run it by itself to test:   uv run servers/papers_server.py
Inspect it in a browser:     uv run mcp dev servers/papers_server.py
"""

from __future__ import annotations

import functools
import os
import xml.etree.ElementTree as ET

# Use the operating system's certificate store (Windows / macOS keychain).
# Needed on company laptops where a security proxy re-signs HTTPS traffic:
# the browser trusts the company certificate, plain Python does not.
import truststore
truststore.inject_into_ssl()

import httpx
from mcp.server.mcpserver import MCPServer  # MCP Python SDK 2.x (was FastMCP in 1.x)

mcp = MCPServer("papers")

OPENALEX = "https://api.openalex.org"
ARXIV = "http://export.arxiv.org/api/query"
EMAIL = os.environ.get("OPENALEX_EMAIL", "")  # puts you in OpenAlex's faster "polite pool"
TIMEOUT = httpx.Timeout(30.0)


# ---------- helpers ----------

def _params(extra: dict) -> dict:
    p = dict(extra)
    if EMAIL:
        p["mailto"] = EMAIL
    return p


def _abstract(inverted: dict | None) -> str:
    """OpenAlex stores abstracts as {word: [positions]}. Rebuild the text."""
    if not inverted:
        return ""
    slots: dict[int, str] = {}
    for word, positions in inverted.items():
        for pos in positions:
            slots[pos] = word
    return " ".join(slots[i] for i in sorted(slots))


def _work(w: dict, with_abstract: bool = True, max_chars: int = 1200) -> dict:
    loc = w.get("primary_location") or {}
    src = loc.get("source") or {}
    out = {
        "title": w.get("display_name"),
        "year": w.get("publication_year"),
        "authors": [a["author"]["display_name"] for a in (w.get("authorships") or [])][:8],
        "venue": src.get("display_name"),
        "cited_by": w.get("cited_by_count"),
        "doi": w.get("doi"),
        "openalex_id": (w.get("id") or "").rsplit("/", 1)[-1],
        "url": loc.get("landing_page_url") or w.get("doi") or w.get("id"),
        "open_access_pdf": (w.get("open_access") or {}).get("oa_url"),
    }
    if with_abstract:
        out["abstract"] = _abstract(w.get("abstract_inverted_index"))[:max_chars]
    return out


async def _get(url: str, params: dict) -> dict:
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True) as c:
        r = await c.get(url, params=_params(params))
        r.raise_for_status()
        return r.json()


def _friendly_errors(fn):
    """Return the real error to Claude instead of a bare 'Error executing tool'."""
    @functools.wraps(fn)
    async def wrapper(*args, **kwargs):
        try:
            return await fn(*args, **kwargs)
        except httpx.HTTPStatusError as e:
            return {"error": f"HTTP {e.response.status_code} from {e.request.url.host}",
                    "detail": e.response.text[:300]}
        except httpx.HTTPError as e:
            return {"error": f"{type(e).__name__}: {e}",
                    "hint": "Network problem: check internet, company proxy/VPN, or certificates."}
    return wrapper


# ---------- tools ----------

@mcp.tool()
@_friendly_errors
async def search_papers(query: str, from_year: int | None = None, limit: int = 10,
                        sort: str = "relevance") -> list[dict] | dict:
    """Search published papers (OpenAlex, ~250M works) by topic.

    Args:
        query: plain-language topic, e.g. "quantization of large language models".
        from_year: only papers from this year onward, e.g. 2022.
        limit: number of results (max 25).
        sort: "relevance" (default), "citations" (most cited first) or "recent".
    """
    sort_map = {"relevance": "relevance_score:desc",
                "citations": "cited_by_count:desc",
                "recent": "publication_date:desc"}
    params = {"search": query, "per-page": min(limit, 25),
              "sort": sort_map.get(sort, "relevance_score:desc")}
    if from_year:
        params["filter"] = f"from_publication_date:{from_year}-01-01"
    data = await _get(f"{OPENALEX}/works", params)
    return [_work(w, max_chars=600) for w in data.get("results", [])]


@mcp.tool()
@_friendly_errors
async def get_paper(identifier: str) -> dict:
    """Get full details and abstract for ONE paper.

    Args:
        identifier: a DOI ("10.48550/arXiv.2210.17323" or a doi.org URL)
                    or an OpenAlex id ("W4385245566").
    """
    ident = identifier.strip()
    if ident.lower().startswith("10."):
        ident = f"https://doi.org/{ident}"
    if ident.startswith("http") and "doi.org" in ident:
        url = f"{OPENALEX}/works/{ident}"
    else:
        url = f"{OPENALEX}/works/{ident.rsplit('/', 1)[-1]}"
    w = await _get(url, {})
    out = _work(w, max_chars=4000)
    out["topics"] = [t["display_name"] for t in (w.get("topics") or [])][:6]
    out["references_count"] = len(w.get("referenced_works") or [])
    return out


@mcp.tool()
@_friendly_errors
async def find_researcher(name: str, institution_hint: str = "") -> list[dict] | dict:
    """Find a professor / researcher and their OpenAlex author id.

    Args:
        name: e.g. "Dan Alistarh".
        institution_hint: optional words to pick the right person, e.g. "ISTA".
    """
    data = await _get(f"{OPENALEX}/authors", {"search": name, "per-page": 8})
    people = []
    for a in data.get("results", []):
        insts = [i.get("display_name") for i in (a.get("last_known_institutions") or [])]
        people.append({
            "name": a.get("display_name"),
            "author_id": (a.get("id") or "").rsplit("/", 1)[-1],
            "institutions": insts,
            "works_count": a.get("works_count"),
            "cited_by": a.get("cited_by_count"),
            "h_index": (a.get("summary_stats") or {}).get("h_index"),
            "top_topics": [t["display_name"] for t in (a.get("topics") or [])][:6],
        })
    if institution_hint:
        hint = institution_hint.lower()
        people.sort(key=lambda p: not any(hint in (i or "").lower() for i in p["institutions"]))
    return people


@mcp.tool()
@_friendly_errors
async def researcher_papers(author_id: str, from_year: int | None = None,
                            limit: int = 15, sort: str = "recent") -> list[dict] | dict:
    """List a researcher's papers (use find_researcher first to get author_id).

    Args:
        author_id: OpenAlex author id, e.g. "A5012345678".
        from_year: only papers from this year onward.
        limit: max 25.
        sort: "recent" (default) or "citations".
    """
    flt = f"author.id:{author_id}"
    if from_year:
        flt += f",from_publication_date:{from_year}-01-01"
    sort_key = "cited_by_count:desc" if sort == "citations" else "publication_date:desc"
    data = await _get(f"{OPENALEX}/works",
                      {"filter": flt, "sort": sort_key, "per-page": min(limit, 25)})
    return [_work(w, max_chars=500) for w in data.get("results", [])]


@mcp.tool()
@_friendly_errors
async def search_arxiv(query: str, limit: int = 10) -> list[dict] | dict:
    """Search arXiv preprints, newest first. Use for very recent work
    (last ~6 months) that journals and OpenAlex may not have yet.

    Args:
        query: topic words, e.g. "speculative decoding".
        limit: max 25.
    """
    params = {"search_query": f"all:{query}", "start": 0,
              "max_results": min(limit, 25),
              "sortBy": "submittedDate", "sortOrder": "descending"}
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True) as c:
        r = await c.get(ARXIV, params=params)
        r.raise_for_status()
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(r.text)
    out = []
    for e in root.findall("a:entry", ns):
        out.append({
            "title": " ".join((e.findtext("a:title", "", ns)).split()),
            "authors": [x.findtext("a:name", "", ns) for x in e.findall("a:author", ns)][:8],
            "published": (e.findtext("a:published", "", ns))[:10],
            "url": e.findtext("a:id", "", ns),
            "abstract": " ".join((e.findtext("a:summary", "", ns)).split())[:800],
        })
    return out


if __name__ == "__main__":
    mcp.run()  # stdio transport: Claude starts this process and talks over stdin/stdout
