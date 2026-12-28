"""Reuse the summary a trusted publisher puts atop its doc as the INDEX description."""

import re

from docs_for_ai.direct_fetch import split_frontmatter
from docs_for_ai.index_io import DESCRIP_MAX_WORDS

# Opt-in per trusted publisher
TRUSTED_SUMMARY_SITES = (
    "https://claude.com/docs/",
    "https://code.claude.com/docs/",
    "https://docs.coderabbit.ai/",
    "https://docs.firecrawl.dev/",
    "https://github.com/biomejs/website/blob/main/src/content/docs/en/",
    "https://github.com/webpro-nl/knip/blob/main/packages/docs/",
    "https://platform.claude.com/docs/",
    "https://vercel.com/docs/",
    "https://vercel.com/kb/",
)
FRONTMATTER_SUMMARY_RE = re.compile(
    r"^(?:description|summary):[ \t]*(?P<val>.*)$", re.MULTILINE
)


def _frontmatter_summary(frontmatter: str) -> str | None:
    match = FRONTMATTER_SUMMARY_RE.search(frontmatter)
    value = match.group("val").strip().strip("\"'") if match else ""
    return value or None


def _summary_line_under_h1(body: str) -> str | None:
    lines = iter(body.splitlines())
    for line in lines:
        if line.startswith("# "):
            next_line = next((rest for rest in lines if rest.strip()), "")
            return next_line[2:].strip() if next_line.startswith("> ") else None
    return None


def _clip_to_max_words(summary: str) -> str:
    words = summary.split()
    if len(words) <= DESCRIP_MAX_WORDS:
        return summary
    return " ".join(words[:DESCRIP_MAX_WORDS]) + "..."


def publisher_summary(content: str, source_url: str) -> str | None:
    """Summary a trusted site publishes atop its doc, clipped to the word limit."""
    if not source_url.startswith(TRUSTED_SUMMARY_SITES):
        return None
    frontmatter, body = split_frontmatter(content)
    summary = _frontmatter_summary(frontmatter) or _summary_line_under_h1(body)
    return _clip_to_max_words(summary) if summary else None
