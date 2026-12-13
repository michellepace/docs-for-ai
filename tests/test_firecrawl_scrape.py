"""FireCrawl scrape path, offline: untitled pages, rate limits, missing key."""

import time

import pytest
from firecrawl.v2.client import FirecrawlClient
from firecrawl.v2.types import Document, DocumentMetadata
from firecrawl.v2.utils.error_handler import RateLimitError
from requests import Response

from docs_for_ai.errors import CurationError
from docs_for_ai.firecrawl_scrape import scrape

URL = "https://example.com/page"


def rate_limited(retry_after: str | None = None) -> RateLimitError:
    """FireCrawl's 429, optionally naming the seconds to wait before retrying."""
    response = Response()
    response.status_code = 429
    if retry_after is not None:
        response.headers["Retry-After"] = retry_after
    return RateLimitError("Rate limit exceeded", 429, response)


def script_firecrawl(
    monkeypatch: pytest.MonkeyPatch, *outcomes: Document | Exception
) -> list[float]:
    """Play one FireCrawl outcome per scrape call, offline; returns the waits slept."""
    remaining = iter(outcomes)

    def scrape_once(*_args: object, **_kwargs: object) -> Document:
        outcome = next(remaining)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    waits: list[float] = []
    monkeypatch.setenv("API_KEY_MCP_FIRECRAWL", "unused")
    monkeypatch.setattr(FirecrawlClient, "scrape", scrape_once)
    monkeypatch.setattr(time, "sleep", waits.append)
    return waits


def test_page_without_a_title_is_untitled(monkeypatch: pytest.MonkeyPatch) -> None:
    page = Document(markdown="body", metadata=DocumentMetadata(title=None))
    script_firecrawl(monkeypatch, page)

    assert scrape(URL) == ("body", "Untitled")


def test_rate_limited_scrape_waits_as_long_as_firecrawl_asks_then_succeeds(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    page = Document(markdown="body", metadata=DocumentMetadata(title="Title"))
    # 90s is longer than the no-header fallback, so ignoring the header fails here.
    waits = script_firecrawl(monkeypatch, rate_limited(retry_after="90"), page)

    assert scrape(URL) == ("body", "Title")
    [wait] = waits
    assert wait >= 90


def test_scrape_rate_limited_twice_fails_with_firecrawls_message(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    script_firecrawl(monkeypatch, rate_limited(), rate_limited())

    with pytest.raises(CurationError, match="Firecrawl error: Rate limit exceeded"):
        scrape(URL)


def test_missing_api_key_fails_naming_the_variable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    script_firecrawl(monkeypatch)  # no outcomes: any scrape call would fail the test
    monkeypatch.delenv("API_KEY_MCP_FIRECRAWL")

    with pytest.raises(
        CurationError, match="Missing API key: set API_KEY_MCP_FIRECRAWL"
    ):
        scrape(URL)
