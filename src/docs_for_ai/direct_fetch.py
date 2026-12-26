"""Resolve a URL to a fetch route (precedence order), fetch and extract its title."""

import re
import tomllib
import urllib.error
import urllib.request
from itertools import pairwise
from pathlib import Path
from typing import Literal, NamedTuple, NoReturn
from urllib.parse import urlparse, urlunparse

from docs_for_ai.errors import CurationError

# Selects a directly-fetched doc's title extractor; None on a route means
# "scrape via FireCrawl".
DocFormat = Literal["markdown", "rst"]

HTTP_NOT_FOUND = 404
FETCH_TIMEOUT_SECONDS = 30
USER_AGENT = "docs-for-ai-curate/1.0"
DIRECT_FETCH_RULES_PATH = Path(__file__).parent / "direct-fetch-rules.toml"
# In precedence order; Quarto index pages may set only `pagetitle`.
FRONTMATTER_TITLE_KEYS = ("title", "pagetitle")
FRONTMATTER_TITLE_RE = re.compile(
    rf"^(?P<key>{'|'.join(FRONTMATTER_TITLE_KEYS)}):[ \t]*(?P<val>.*)$", re.MULTILINE
)
ANCHOR_LINK_RE = re.compile(r"^\[(?P<text>.+?)\]\(#.*\)$")
# Accepted shapes: a blob file on main/master ending in .md/.mdx/.qmd.
# Groups: owner, repo, ref, path-without-extension, extension.
GITHUB_BLOB_RE = re.compile(
    r"^https://github\.com/([^/]+)/([^/]+)/blob/(main|master)/(.+)\.(md|mdx|qmd)$",
    re.IGNORECASE,
)
STRIPPED_SUFFIXES = (".rst.txt", ".html", ".mdx", ".qmd", ".md", ".rst", ".txt")
_STRIPPED_SUFFIX_RE = re.compile(
    r"(?:" + "|".join(re.escape(suffix) for suffix in STRIPPED_SUFFIXES) + r")$",
    re.IGNORECASE,
)
# Raw URLs fetched and recorded as-is, mapped to their format. Checked in order,
# so `.rst.txt` must precede `.txt`; any other `.txt` (e.g. llms.txt) reads as
# markdown.
RAW_SUFFIXES: dict[str, DocFormat] = {
    ".md": "markdown",
    ".rst.txt": "rst",
    ".txt": "markdown",
}


def _fail(label: str, detail: str = "", locus: str = "") -> NoReturn:
    """Fail with a `label[: detail][ — locus]` message."""
    message = label
    if detail:
        message += f": {detail}"
        if locus:
            message += f" — {locus}"
    elif locus:
        message += f": {locus}"
    raise CurationError(message)


def is_github_url(url: str) -> bool:
    """True if the URL is on a GitHub host; its shape is validated downstream."""
    return urlparse(url).netloc.lower() in {"github.com", "raw.githubusercontent.com"}


def _raw_suffix(url: str) -> str | None:
    """The first `RAW_SUFFIXES` key the URL's path ends with, else None."""
    path = urlparse(url).path
    return next((suffix for suffix in RAW_SUFFIXES if path.endswith(suffix)), None)


class FetchRoute(NamedTuple):
    """How to source a URL: its format, the URL to fetch, and the outputs.

    `doc_format` is None for FireCrawl, else `"markdown"` or `"rst"` — it selects
    the title extractor.
    `fetch_url` is fetched directly for a `doc_format`; for FireCrawl it is the
    URL scraped.
    `canonical_url` (recorded as `<source_url>`) is query/fragment-free, and
    resolves back to this same route when sync-index re-curates it.
    `filename` is the resolved output filename.
    """

    doc_format: DocFormat | None
    fetch_url: str
    canonical_url: str
    filename: str


def _strip_query_fragment(url: str) -> str:
    """Drop any `?query` and `#fragment`, keeping scheme, host, and path."""
    return urlunparse(urlparse(url)._replace(query="", fragment=""))


def _has_doc_suffix(url: str) -> bool:
    """True when the URL's path ends in a doc/view suffix (`.html`, `.md`, …)."""
    return _STRIPPED_SUFFIX_RE.search(urlparse(url).path) is not None


def _slugify(text: str) -> str:
    """Lowercase `text` to a hyphen-joined `[a-z0-9]` slug (empty if no usable char)."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _strip_doc_suffix(text: str) -> str:
    """Drop one trailing doc/view suffix (`.html`, `.rst.txt`, `.md`, …), if any."""
    return _STRIPPED_SUFFIX_RE.sub("", text)


def filename_from_canonical_url(url: str, ext: str = "md") -> str:
    """Slugify a URL path into a `{slug}.{ext}` filename.

    A trailing doc/view suffix is stripped first, then a `docs` segment and any
    prefix before it are dropped to avoid a redundant `docs-` slug.
    """
    path = _strip_doc_suffix(urlparse(url).path.strip("/"))
    segments = [s for s in path.split("/") if s]
    if "docs" in segments:
        segments = segments[segments.index("docs") + 1 :]
    slug = _slugify("-".join(segments))
    return f"{slug or 'index'}.{ext}"


def _matches_prefix(url: str, prefixes: list[str]) -> bool:
    """True when `url`, or the page of a `.md` twin, falls under a registry prefix.

    Boundary-safe: the prefix root page itself (and so its twin) matches.
    """
    return any(f"{url.removesuffix('.md')}/".startswith(p) for p in prefixes)


def _raw_route(url: str) -> FetchRoute | None:
    """A raw `.md`/`.txt` URL, fetched and recorded as-is, else None.

    With no rule vouching for a page twin, the raw URL is the only one known to
    fetch directly, so it stays canonical; its filename keeps the URL's suffix.
    """
    suffix = _raw_suffix(url)
    if suffix is None:
        return None
    filename = filename_from_canonical_url(url, ext=suffix.removeprefix("."))
    return FetchRoute(RAW_SUFFIXES[suffix], url, url, filename)


def _github_route(url: str) -> FetchRoute:
    """A GitHub blob fetched from its raw twin; the blob URL stays canonical."""
    raw_url = github_blob_to_raw_url(url)
    return FetchRoute("markdown", raw_url, url, github_filename_from_blob_url(url))


def _append_md_route(url: str) -> FetchRoute | None:
    """Map a page and its `.md` twin to one route, recorded as the page.

    Dotted names (`convex.config.ts`, `v1.2`) are pages too. A twin whose page
    has a doc suffix (`page.html.md`) is declined: that page wouldn't route back.
    """
    if url.endswith(".md"):  # before the page check: `.md` is itself a doc suffix
        canonical = url.removesuffix(".md")
        if _has_doc_suffix(canonical):
            return None
    elif not _has_doc_suffix(url):
        canonical = url
    else:
        return None
    return FetchRoute(
        "markdown", f"{canonical}.md", canonical, filename_from_canonical_url(canonical)
    )


def _firecrawl_route(url: str) -> FetchRoute:
    """No direct twin: scrape the URL via FireCrawl (doc_format None)."""
    return FetchRoute(None, url, url, filename_from_canonical_url(url))


TRANSFORMS = {"append-md": _append_md_route}


def resolve_route(url: str, rules: dict[str, list[str]]) -> FetchRoute:
    """Resolve a URL to its fetch source and outputs, in precedence order."""
    url = _strip_query_fragment(url).rstrip("/")
    if is_github_url(url):
        return _github_route(url)
    for name, prefixes in rules.items():
        if _matches_prefix(url, prefixes) and (route := TRANSFORMS[name](url)):
            return route
    return _raw_route(url) or _firecrawl_route(url)


def _normalise_prefixes(rules: dict[str, list[str]]) -> dict[str, list[str]]:
    """Ensure every registry prefix ends in `/` so prefix matching is boundary-safe."""
    return {
        name: [p if p.endswith("/") else f"{p}/" for p in prefixes]
        for name, prefixes in rules.items()
    }


def load_direct_fetch_rules(
    path: Path = DIRECT_FETCH_RULES_PATH,
) -> dict[str, list[str]]:
    """Load the `(transform → URL-prefixes)` registry; unknown transforms fail loud."""
    rules = tomllib.loads(path.read_text())
    unknown = [name for name in rules if name not in TRANSFORMS]
    if unknown:
        joined = ", ".join(unknown)
        _fail("Unknown transform", joined, str(path))
    return _normalise_prefixes(rules)


def github_blob_to_raw_url(url: str) -> str:
    """Convert a GitHub blob `.md`/`.mdx`/`.qmd` URL (main/master) to its raw URL."""
    match = GITHUB_BLOB_RE.match(url)
    if match is None:
        _fail(
            "Not a GitHub blob URL",
            "expected https://github.com/<user>/<repo>/blob/(main|master)/"
            "<path>.(md|mdx|qmd)",
            url,
        )
    owner, repo, ref, path, ext = match.groups()
    return f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}.{ext}"


def github_filename_from_blob_url(url: str) -> str:
    """Filename for a GitHub blob URL, e.g. `.../docs/a/b.mdx` → `a-b.mdx`."""
    match = GITHUB_BLOB_RE.match(url)
    if match is None:
        _fail("Not a GitHub blob URL", locus=url)
    segments = match.group(4).split("/")
    if segments and segments[0] == "docs":
        segments = segments[1:]
    # Avoid clashing with the collection's README.md
    if [s.lower() for s in segments] == ["readme"]:
        segments = [match.group(2), "readme"]
    slug = _slugify("-".join(segments))
    return f"{slug or 'index'}.{match.group(5).lower()}"


def split_frontmatter(content: str) -> tuple[str, str]:
    """`(frontmatter, body)`; frontmatter is empty when the doc has none."""
    text = content.lstrip()
    if text.startswith("---\n"):
        end = text.find("\n---", len("---\n"))
        if end != -1:
            return text[len("---\n") : end], text[end + len("\n---") :]
    return "", text


def _title_from_frontmatter(frontmatter: str) -> str | None:
    """The first non-empty value among `FRONTMATTER_TITLE_KEYS`, if any."""
    values = {
        match.group("key"): match.group("val").strip().strip("\"'")
        for match in FRONTMATTER_TITLE_RE.finditer(frontmatter)
    }
    return next(
        (values[key] for key in FRONTMATTER_TITLE_KEYS if values.get(key)), None
    )


def _title_from_h1(body: str) -> str | None:
    """The first H1 heading in a document body as plain text, if any."""
    # A '#' line inside a code fence isn't a heading
    in_fence = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence and stripped.startswith("# "):
            heading = stripped[2:].strip()
            # An H1 as '# [Title](#title)', yields 'Title'.
            anchor = ANCHOR_LINK_RE.match(heading)
            return anchor.group("text").strip() if anchor else heading
    return None


def _title_from_url(url: str) -> str:
    """A human-readable fallback title derived from the URL's page name."""
    segments = [s for s in _strip_doc_suffix(urlparse(url).path).split("/") if s]
    if segments and segments[-1].lower() == "index":
        segments.pop()  # an index page is named by its directory
    name = segments[-1] if segments else ""
    return " ".join(w.capitalize() for w in name.split("-")) or "Untitled"


def _is_rst_adornment(line: str) -> bool:
    """True when a line is a run of a single RST adornment (punctuation) character."""
    stripped = line.strip()
    return bool(stripped) and len(set(stripped)) == 1 and not stripped[0].isalnum()


def _title_from_rst(content: str) -> str | None:
    """The first RST section title: a text line above an adornment that spans it."""
    for text, underline in pairwise(content.splitlines()):
        title = text.strip()
        if (
            title
            and not _is_rst_adornment(text)  # skip an overline
            and _is_rst_adornment(underline)
            and len(underline.strip()) >= len(title)
        ):
            return title
    return None


def extract_md_title(content: str, markdown_url: str) -> str:
    """Resolve a title: frontmatter, else the body's first H1, else the URL."""
    frontmatter, body = split_frontmatter(content)
    return (
        _title_from_frontmatter(frontmatter)
        or _title_from_h1(body)
        or _title_from_url(markdown_url)
    )


def extract_rst_title(content: str, rst_url: str) -> str:
    """Resolve an RST title: first underlined heading, else the URL filename."""
    return _title_from_rst(content) or _title_from_url(rst_url)


TITLE_EXTRACTORS = {"markdown": extract_md_title, "rst": extract_rst_title}


def extract_title(content: str, doc_format: DocFormat, url: str) -> str:
    """Resolve a title for `content` via the route format's title extractor."""
    return TITLE_EXTRACTORS[doc_format](content, url)


def fetch_text(fetch_url: str) -> str:
    """Fetch text from `fetch_url`."""
    # S310: doc URL is operator-supplied via the CLI
    request = urllib.request.Request(  # noqa: S310
        fetch_url, headers={"User-Agent": USER_AGENT}
    )
    try:
        with urllib.request.urlopen(  # noqa: S310
            request, timeout=FETCH_TIMEOUT_SECONDS
        ) as response:
            text = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        if exc.code == HTTP_NOT_FOUND:
            _fail("Fetch failed", "404 not found", fetch_url)
        _fail("Fetch failed", f"HTTP {exc.code}", fetch_url)
    except (urllib.error.URLError, OSError, UnicodeDecodeError) as exc:
        _fail("Fetch failed", str(exc), fetch_url)
    return text
