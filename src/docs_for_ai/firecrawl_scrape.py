"""FireCrawl scrape path, dispatched from curate-doc orchestrator."""

import time
import warnings
from os import environ

from docs_for_ai.errors import CurationError

# Mute upstream firecrawl pydantic field-shadow warning.
with warnings.catch_warnings():
    warnings.filterwarnings(
        "ignore",
        message='Field name "json" .* shadows an attribute in parent',
        category=UserWarning,
    )
    from firecrawl import Firecrawl
    from firecrawl.v2.types import Document
    from firecrawl.v2.utils.error_handler import FirecrawlError, RateLimitError

RATE_LIMIT_WINDOW_SECONDS = 60  # FireCrawl counts requests per minute
RETRY_MARGIN_SECONDS = 2  # retrying a moment early would waste the one retry


def _get_firecrawl_client() -> Firecrawl:
    """Get Firecrawl client with API key from environment."""
    api_key = environ.get("API_KEY_MCP_FIRECRAWL")
    if not api_key:
        msg = "Missing API key: set API_KEY_MCP_FIRECRAWL"
        raise CurationError(msg)
    return Firecrawl(api_key=api_key)


def _perform_scrape(firecrawl: Firecrawl, url: str) -> tuple[str, str]:
    """Make one Firecrawl scrape call and return `(markdown, title)`."""
    result = firecrawl.scrape(
        url,
        formats=["markdown"],
        only_main_content=True,  # Excl. nav menu, footer, sidebars, etc.
        remove_base64_images=True,  # Removes base64 strings (keeps alt text)
        wait_for=3000,  # Wait to capture dynamic content (3 seconds)
        max_age=86400000,  # Use cached content for speed (24 hours)
    )

    # Document unless `alexandria=` is passed, which we never do
    if not isinstance(result, Document) or not result.markdown:
        msg = f"No content scraped: {url}"
        raise CurationError(msg)

    title = result.metadata.title if result.metadata else None
    return result.markdown, title or "Untitled"


def _seconds_until_retry(error: RateLimitError) -> int:
    """How long FireCrawl asks us to wait: its `Retry-After` header, else a minute."""
    headers = error.response.headers if error.response is not None else {}
    retry_after = headers.get("Retry-After", "")
    asked = int(retry_after) if retry_after.isdigit() else RATE_LIMIT_WINDOW_SECONDS
    return asked + RETRY_MARGIN_SECONDS


def _scrape_waiting_out_rate_limit(firecrawl: Firecrawl, url: str) -> tuple[str, str]:
    """Scrape; if rate limited, wait as FireCrawl asks and scrape once more."""
    try:
        return _perform_scrape(firecrawl, url)
    except RateLimitError as error:
        wait_seconds = _seconds_until_retry(error)
        # The fetch layer's one print: a silent wait looks like a hang.
        print(f"⏳ Rate limited: retrying in {wait_seconds}s")
        time.sleep(wait_seconds)
        return _perform_scrape(firecrawl, url)


def scrape(url: str) -> tuple[str, str]:
    """Scrape URL via the Firecrawl SDK, returning `(markdown, title)`.

    A rate-limited scrape waits and retries once; any other failure, or a
    second rate limit, raises `CurationError`.
    """
    firecrawl = _get_firecrawl_client()

    try:
        return _scrape_waiting_out_rate_limit(firecrawl, url)

    except CurationError:
        raise  # already a clean failure (e.g. empty content), so don't re-wrap it

    except FirecrawlError as e:
        msg = f"Firecrawl error: {e} — {url}"
        raise CurationError(msg) from e

    except OSError as e:  # connection and timeout failures are OSErrors
        msg = f"Network error: {e} — {url}"
        raise CurationError(msg) from e

    except Exception as e:
        msg = f"Unexpected error: {type(e).__name__}: {e} — {url}"
        raise CurationError(msg) from e
