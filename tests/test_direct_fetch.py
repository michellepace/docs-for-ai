"""Direct-fetch route resolution & fetching."""

from textwrap import dedent
from typing import TYPE_CHECKING

import pytest

from docs_for_ai.direct_fetch import (
    STRIPPED_SUFFIXES,
    extract_md_title,
    extract_rst_title,
    fetch_text,
    filename_from_canonical_url,
    github_blob_to_raw_url,
    github_filename_from_blob_url,
    is_github_url,
    load_direct_fetch_rules,
    resolve_route,
)
from docs_for_ai.errors import CurationError

if TYPE_CHECKING:
    from pathlib import Path


class TestIsGithubUrl:
    """is_github_url: a host-only gate; URL shape is validated downstream."""

    @pytest.mark.parametrize(
        ("url", "expected"),
        [
            ("https://raw.githubusercontent.com/astral-sh/uv/main/docs/x.md", True),
            ("https://github.com/astral-sh/uv/blob/main/docs/x.md", True),
            ("https://github.com/astral-sh/uv/blob/main/README.md", True),
            ("https://github.com/astral-sh/uv", True),
            ("https://github.com/astral-sh/uv/tree/main/docs", True),
            ("https://docs.astral.sh/uv/reference/cli/index.md", False),
            ("https://shiny.posit.co/py/docs/overview.html", False),
        ],
    )
    def test_classifies_url(self, url: str, expected: bool) -> None:  # noqa: FBT001 — bool is the correct param type for a URL classifier test
        assert is_github_url(url) is expected


class TestLoadDirectFetchRules:
    """Registry loader: TOML `(transform → prefixes)`; unknown transforms fail loud."""

    def test_loads_and_normalises_prefixes(self, tmp_path: Path) -> None:
        """Parses transform → prefix lists; appends a missing trailing slash to each."""
        rules_file = tmp_path / "direct-fetch-rules.toml"
        rules_file.write_text(
            'append-md = ["https://vercel.com/docs/", "https://code.claude.com/docs"]\n'
        )
        assert load_direct_fetch_rules(rules_file) == {
            "append-md": [
                "https://vercel.com/docs/",
                "https://code.claude.com/docs/",
            ],
        }

    def test_unknown_transform_key_fails_loud(self, tmp_path: Path) -> None:
        rules_file = tmp_path / "direct-fetch-rules.toml"
        rules_file.write_text('mystery-transform = ["https://x.io/"]\n')
        with pytest.raises(CurationError, match="Unknown transform") as exc:
            load_direct_fetch_rules(rules_file)
        assert "mystery-transform" in str(exc.value)


# Registry prefixes for the offline routing tests below. A FetchRoute is a
# NamedTuple, so it compares equal to a plain (doc_format, fetch_url,
# canonical_url, filename) tuple — expectations are written as those tuples.
MD = "https://vercel.com/docs"
RULES = {"append-md": [f"{MD}/"]}


class TestResolveRoute:
    """The routing decision: doc_format, fetch URL, canonical, filename."""

    @pytest.mark.parametrize(
        ("url", "expected"),
        [
            (
                f"{MD}/storage.md",
                ("markdown", f"{MD}/storage.md", f"{MD}/storage", "storage.md"),
            ),
            (
                f"{MD}/storage.md?v=2",
                ("markdown", f"{MD}/storage.md", f"{MD}/storage", "storage.md"),
            ),
            (
                f"{MD}/guides/auth.md",
                (
                    "markdown",
                    f"{MD}/guides/auth.md",
                    f"{MD}/guides/auth",
                    "guides-auth.md",
                ),
            ),
            (
                f"{MD}/storage",
                ("markdown", f"{MD}/storage.md", f"{MD}/storage", "storage.md"),
            ),
            (
                f"{MD}/worktrees#x",
                ("markdown", f"{MD}/worktrees.md", f"{MD}/worktrees", "worktrees.md"),
            ),
            (
                f"{MD}/worktrees/?v=2",
                ("markdown", f"{MD}/worktrees.md", f"{MD}/worktrees", "worktrees.md"),
            ),
            (
                f"{MD}/v2.0/api",
                ("markdown", f"{MD}/v2.0/api.md", f"{MD}/v2.0/api", "v2-0-api.md"),
            ),
            (
                f"{MD}/page.html",
                (None, f"{MD}/page.html", f"{MD}/page.html", "page.md"),
            ),
            (f"{MD}/page.mdx", (None, f"{MD}/page.mdx", f"{MD}/page.mdx", "page.md")),
            (f"{MD}.md", ("markdown", f"{MD}.md", MD, "index.md")),
            (
                f"{MD}/v1.2.md",
                ("markdown", f"{MD}/v1.2.md", f"{MD}/v1.2", "v1-2.md"),
            ),
            (
                f"{MD}/config/app.config.ts",
                (
                    "markdown",
                    f"{MD}/config/app.config.ts.md",
                    f"{MD}/config/app.config.ts",
                    "config-app-config-ts.md",
                ),
            ),
            (
                f"{MD}/page.html.md",
                (
                    "markdown",
                    f"{MD}/page.html.md",
                    f"{MD}/page.html.md",
                    "page-html.md",
                ),
            ),
            (
                f"{MD}/llms.txt",
                ("markdown", f"{MD}/llms.txt", f"{MD}/llms.txt", "llms.txt"),
            ),
            (
                "https://example.com/docs/notes.md",
                (
                    "markdown",
                    "https://example.com/docs/notes.md",
                    "https://example.com/docs/notes.md",
                    "notes.md",
                ),
            ),
            (
                "https://example.com/llms.txt",
                (
                    "markdown",
                    "https://example.com/llms.txt",
                    "https://example.com/llms.txt",
                    "llms.txt",
                ),
            ),
            (
                "https://example.com/hello.rst.txt",
                (
                    "rst",
                    "https://example.com/hello.rst.txt",
                    "https://example.com/hello.rst.txt",
                    "hello.rst.txt",
                ),
            ),
            (
                "https://example.com/docs/page",
                (
                    None,
                    "https://example.com/docs/page",
                    "https://example.com/docs/page",
                    "page.md",
                ),
            ),
            (
                "https://example.com",
                (None, "https://example.com", "https://example.com", "index.md"),
            ),
        ],
        ids=[
            "registry-md-twin-collapses-to-page",
            "registry-md-query-stripped",
            "registry-md-nested-reverse-maps",
            "registry-no-suffix-appends-md",
            "registry-no-suffix-fragment-stripped",
            "registry-trailing-slash-before-query-stripped",
            "registry-dot-in-nonfinal-segment",
            "registry-html-suffix-declines-firecrawls",
            "registry-mdx-suffix-declines-firecrawls",
            "registry-root-md-twin-collapses-to-page",
            "registry-dotted-md-twin-collapses-to-page",
            "registry-dotted-page-appends-md",
            "registry-doc-suffixed-md-falls-through-to-raw",
            "registry-txt-falls-through-to-raw",
            "off-registry-md-fetched-and-recorded-as-is",
            "off-registry-txt-read-as-markdown",
            "off-registry-rst-txt-read-as-rst",
            "unmatched-path-firecrawls",
            "bare-domain-firecrawls",
        ],
    )
    def test_routes_url(
        self, url: str, expected: tuple[str | None, str, str, str]
    ) -> None:
        """Registry transform → raw `.md`/`.txt` → FireCrawl, in precedence."""
        assert resolve_route(url, RULES) == expected

    @pytest.mark.parametrize(
        "url",
        [
            f"{MD}/storage",
            f"{MD}/storage.md",
            f"{MD}.md",
            f"{MD}/v1.2.md",
            f"{MD}/page.html.md",
            "https://example.com/docs/notes.md",
            "https://example.com/llms.txt",
            "https://example.com/_sources/panel.rst.txt",
            "https://github.com/o/r/blob/main/docs/guide.md",
            "https://example.com/docs/page",
        ],
        ids=[
            "registry-page",
            "registry-md-twin",
            "registry-root-md-twin",
            "registry-dotted-md",
            "registry-doc-suffixed-md",
            "off-registry-md",
            "off-registry-txt",
            "off-registry-rst-txt",
            "github-blob",
            "firecrawl",
        ],
    )
    def test_recorded_url_resolves_to_the_same_route(self, url: str) -> None:
        """sync-index re-resolves the recorded <source_url>; it must not re-route."""
        route = resolve_route(url, RULES)
        assert resolve_route(route.canonical_url, RULES) == route

    def test_github_blob_resolves_to_raw_route(self) -> None:
        """A GitHub blob URL resolves to its raw twin, ahead of the registry."""
        url = "https://github.com/o/r/blob/main/docs/guide.md"
        assert resolve_route(url, RULES) == (
            "markdown",
            "https://raw.githubusercontent.com/o/r/main/docs/guide.md",
            url,
            "guide.md",
        )


class TestFilenameFromCanonicalUrl:
    """Non-GitHub URL path → filename (slugified, doc/view suffix stripped)."""

    @pytest.mark.parametrize(
        ("url", "ext", "expected"),
        [
            (
                "https://clerk.com/docs/guides/users/inviting",
                "md",
                "guides-users-inviting.md",
            ),
            ("https://vercel.com/docs/monorepos", "md", "monorepos.md"),
            (
                "https://biomejs.dev/guides/configure-biome/",
                "md",
                "guides-configure-biome.md",
            ),
            ("https://docs.convex.dev/auth/convex-auth", "md", "auth-convex-auth.md"),
            ("https://site.com/Getting_Started", "md", "getting-started.md"),
            ("https://site.com/docs/v2.0/api", "md", "v2-0-api.md"),
            ("https://site.com/docs/guide?v=2#frag", "md", "guide.md"),
            ("https://example.com", "md", "index.md"),
            (
                "https://rich.readthedocs.io/en/stable/_sources/panel.rst.txt",
                "rst.txt",
                "en-stable-sources-panel.rst.txt",
            ),
            ("https://ui.shadcn.com/llms.txt", "txt", "llms.txt"),
            ("https://site.com/guide.html", "md", "guide.md"),
            ("https://site.com/notes.md", "md", "notes.md"),
            ("https://site.com/page.HTML", "md", "page.md"),
            ("https://site.com/notes.MD", "md", "notes.md"),
            ("https://example.com/docs/", "md", "index.md"),
            ("panel", "txt", "panel.txt"),
            ("panel", "md", "panel.md"),
        ],
        ids=[
            "docs-segment-and-prefix-dropped",
            "docs-segment-dropped",
            "trailing-slash-stripped",
            "docs-subdomain-is-not-a-path-segment",
            "uppercase-and-underscore-slugged",
            "dot-in-nonfinal-segment-slugged",
            "query-and-fragment-stripped",
            "empty-path-falls-back-to-index",
            "rst-txt-suffix-stripped-whole",
            "txt-suffix-stripped",
            "html-suffix-stripped-ext-md",
            "md-suffix-stripped-name-kept",
            "html-suffix-case-insensitive",
            "md-suffix-case-insensitive",
            "bare-docs-root-falls-back-to-index",
            "ext-overrides-the-default",
            "ext-md-is-the-default",
        ],
    )
    def test_derives_filename(self, url: str, ext: str, expected: str) -> None:
        assert filename_from_canonical_url(url, ext=ext) == expected


# GitHub Blob URLs and their raw twins, one per extension curate must preserve.
URL_GH_BLOB_MD = (
    "https://github.com/astral-sh/uv/blob/main/docs/getting-started/first-steps.md"
)
URL_GH_RAW_TWIN_MD = (
    "https://raw.githubusercontent.com/astral-sh/uv/main/"
    "docs/getting-started/first-steps.md"
)
URL_GH_BLOB_MDX = (
    "https://github.com/biomejs/website/blob/main/"
    "src/content/docs/guides/getting-started.mdx"
)
URL_GH_RAW_TWIN_MDX = (
    "https://raw.githubusercontent.com/biomejs/website/main/"
    "src/content/docs/guides/getting-started.mdx"
)
URL_GH_BLOB_QMD = (
    "https://github.com/posit-dev/py-shiny-site/blob/main/get-started/deploy-cloud.qmd"
)
URL_GH_RAW_TWIN_QMD = (
    "https://raw.githubusercontent.com/posit-dev/py-shiny-site/main/"
    "get-started/deploy-cloud.qmd"
)
# Two subdirectories deep, where the others are one.
URL_GH_BLOB_DEEPLY_NESTED = (
    "https://github.com/astral-sh/uv/blob/main/docs/concepts/projects/dependencies.md"
)


class TestGithubBlobToRawUrl:
    """Blob → raw GitHub URL validation and normalisation."""

    @pytest.mark.parametrize(
        ("blob_url", "raw_url"),
        [
            (URL_GH_BLOB_MD, URL_GH_RAW_TWIN_MD),
            (
                "https://github.com/o/r/blob/master/docs/x.md",
                "https://raw.githubusercontent.com/o/r/master/docs/x.md",
            ),
            (URL_GH_BLOB_MDX, URL_GH_RAW_TWIN_MDX),
            (URL_GH_BLOB_QMD, URL_GH_RAW_TWIN_QMD),
        ],
    )
    def test_blob_url_becomes_raw(self, blob_url: str, raw_url: str) -> None:
        assert github_blob_to_raw_url(blob_url) == raw_url

    @pytest.mark.parametrize(
        "url",
        [
            "https://raw.githubusercontent.com/astral-sh/uv/main/docs/x.md",
            "https://github.com/astral-sh/uv",
            "https://github.com/astral-sh/uv/tree/main/docs",
            "https://github.com/astral-sh/uv/blob/dev/docs/x.md",
            "https://github.com/astral-sh/uv/blob/main/pyproject.toml",
            "https://github.com/astral-sh/uv/blob/main/docs/x.rst",
        ],
    )
    def test_non_blob_url_fails(self, url: str) -> None:
        """Raw, repo root, tree/, other branch, unsupported ext are all refused."""
        with pytest.raises(CurationError, match="Not a GitHub blob URL"):
            github_blob_to_raw_url(url)


class TestGithubFilenameFromBlobUrl:
    """Filename derivation from a GitHub blob URL."""

    @pytest.mark.parametrize(
        ("blob_url", "expected"),
        [
            (URL_GH_BLOB_MD, "getting-started-first-steps.md"),
            (URL_GH_BLOB_DEEPLY_NESTED, "concepts-projects-dependencies.md"),
            ("https://github.com/o/my-repo/blob/main/README.md", "my-repo-readme.md"),
            ("https://github.com/o/r/blob/main/docs/index.md", "index.md"),
            (URL_GH_BLOB_MDX, "src-content-docs-guides-getting-started.mdx"),
            (URL_GH_BLOB_QMD, "get-started-deploy-cloud.qmd"),
            (
                "https://github.com/o/r/blob/main/docs/users/installation_and_usage.md",
                "users-installation-and-usage.md",
            ),
            (
                "https://github.com/o/r/blob/main/docs/Getting.Started.md",
                "getting-started.md",
            ),
            ("https://github.com/o/r/blob/main/docs/_.md", "index.md"),
        ],
        ids=[
            "docs-prefix-dropped",
            "deeply-nested",
            "main-readme-prefixed-with-repo",
            "docs-index",
            "mdx-extension-kept",
            "qmd-extension-kept",
            "underscores-slugged",
            "dots-and-uppercase-slugged",
            "empty-slug-falls-back-to-index",
        ],
    )
    def test_derives_expected_name(self, blob_url: str, expected: str) -> None:
        assert github_filename_from_blob_url(blob_url) == expected


class TestExtractMarkdownTitle:
    """Markdown title: frontmatter title → pagetitle → body H1 → URL path."""

    @pytest.mark.parametrize(
        ("content", "url", "expected"),
        [
            (
                "---\ntitle: Working on projects\n---\n# Heading\n",
                "x",
                "Working on projects",
            ),
            (
                '---\ntitle: "Managing dependencies"\n---\n',
                "x",
                "Managing dependencies",
            ),
            (
                "---\ntitle: 'Managing dependencies'\n---\n",
                "x",
                "Managing dependencies",
            ),
            ("---\ndescription: x\n---\n# Python versions\n", "x", "Python versions"),
            ("---\ntitle: ''\n---\n# Real Heading\n", "x", "Real Heading"),
            (
                "---\ntitle:\nauthor: Ada\n---\n# Real Heading\n",
                "x",
                "Real Heading",
            ),
            (
                '---\npagetitle: "Shiny Components"\n---\n# Heading\n',
                "x",
                "Shiny Components",
            ),
            (
                "---\npagetitle: Shiny Chatbots\ntitle: Chatbots\n---\n",
                "x",
                "Chatbots",
            ),
            ("\n---\ntitle: RAG\n---\n# Not this\n", "x", "RAG"),
            (
                "---\nlisting:\n  # sort: false keeps order\n---\n# Real Heading\n",
                "x",
                "Real Heading",
            ),
            ("# First steps\n\nbody\n", "x", "First steps"),
            ("# [CLI Reference](#cli-reference)\n", "x", "CLI Reference"),
            ("```python\n# not a heading\n```\n# Real Title\n", "x", "Real Title"),
            (
                "no headings here\n",
                "https://raw.githubusercontent.com/o/r/main/docs/getting-started.md",
                "Getting Started",
            ),
            (
                "## Project metadata\n",
                "https://docs.astral.sh/uv/reference/settings/index.md",
                "Settings",
            ),
            ("no headings here\n", "https://x.io/index.md", "Untitled"),
        ],
        ids=[
            "frontmatter-wins-over-h1",
            "strips-double-quotes",
            "strips-single-quotes",
            "missing-title-key-falls-to-h1",
            "empty-title-falls-to-h1",
            "empty-title-does-not-take-the-next-line",
            "pagetitle-names-a-page-without-title",
            "title-wins-over-pagetitle",
            "frontmatter-after-leading-blank-line",
            "yaml-comment-in-frontmatter-is-not-an-h1",
            "first-h1-without-frontmatter",
            "unwraps-h1-anchor-link",
            "ignores-hash-in-code-fence",
            "url-basename-title-cased-fallback",
            "index-page-is-titled-by-its-directory",
            "root-index-page-is-untitled",
        ],
    )
    def test_resolves_title(self, content: str, url: str, expected: str) -> None:
        assert extract_md_title(content, url) == expected


class TestExtractRstTitle:
    """RST title: first underlined heading → URL filename stem."""

    @pytest.mark.parametrize(
        ("content", "url", "expected"),
        [
            (
                # Tilde underline is as valid as '='; the first title still wins.
                dedent("""\
                    .. _target:

                    First Title
                    ~~~~~~~~~~~

                    Second Title
                    ============
                    """),
                "https://x.io/_sources/ignored.rst.txt",
                "First Title",
            ),
            (
                "A Longer Heading\n===\n\nbody with a stray short rule.\n",
                "https://x.io/_sources/fallback.rst.txt",
                "Fallback",
            ),
            (
                "just prose, no heading at all\n",
                "https://x.io/_sources/panel.rst.txt",
                "Panel",
            ),
        ],
        ids=[
            "first-underlined-title-wins",
            "underline-must-span-the-title",
            "no-heading-falls-back-to-url-stem",
        ],
    )
    def test_resolves_title(self, content: str, url: str, expected: str) -> None:
        assert extract_rst_title(content, url) == expected


@pytest.mark.parametrize("suffix", STRIPPED_SUFFIXES)
def test_filename_and_title_strip_the_same_suffixes(suffix: str) -> None:
    url = f"https://x.io/name{suffix}"
    assert filename_from_canonical_url(url) == "name.md"
    assert extract_md_title("no heading here\n", url) == "Name"


@pytest.mark.direct_fetch
class TestFetchText:
    """Source fetch over HTTP, with structured 404/network failure."""

    def test_fetches_real_source(self) -> None:
        url = (
            "https://raw.githubusercontent.com/astral-sh/uv/main/"
            "docs/getting-started/first-steps.md"
        )
        text = fetch_text(url)
        assert len(text) > 0

    def test_404_fails_with_not_found(self) -> None:
        url = (
            "https://raw.githubusercontent.com/astral-sh/uv/main/"
            "docs/zzz-does-not-exist-xyz.md"
        )
        with pytest.raises(CurationError, match="404 not found"):
            fetch_text(url)


@pytest.mark.direct_fetch
@pytest.mark.parametrize(
    ("page", "expected_title"),
    [
        ("panel", "Panel"),
        ("syntax", "Syntax"),
        ("markup", "Console Markup"),
    ],
)
def test_real_rich_rst_source_fetches_as_is_and_titles(
    page: str, expected_title: str
) -> None:
    url = f"https://rich.readthedocs.io/en/stable/_sources/{page}.rst.txt"
    route = resolve_route(url, load_direct_fetch_rules())
    assert route == ("rst", url, url, f"en-stable-sources-{page}.rst.txt")
    content = fetch_text(route.fetch_url)
    assert extract_rst_title(content, route.canonical_url) == expected_title
