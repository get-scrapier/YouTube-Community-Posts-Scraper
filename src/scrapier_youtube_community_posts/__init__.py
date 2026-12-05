"""Official Python client for the Scrapier ``youtube-community-posts`` endpoint.

Scrape a YouTube channel's community posts, polls included.

Walks a channel's community tab, twenty-five posts a page, with the
text, the engagement, any images, and -- for polls -- the choices and
their vote shares.

The part of a creator's output that is not video, and the cheapest read
on what their audience is actually being asked.

::

    from scrapier_youtube_community_posts import YoutubeCommunityPosts

    client = YoutubeCommunityPosts(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for post in client.iter_community_posts("@MrBeast",
                                            max_items=75):
        if post["attachment_type"] == "poll":
            print(post["text"][:60], post["poll_choices"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncYoutubeCommunityPosts` is the same surface, awaited.

One package per endpoint: this one wraps ``youtube-community-posts`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncYoutubeCommunityPosts
from .client import YoutubeCommunityPosts
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "YoutubeCommunityPosts",
    "AsyncYoutubeCommunityPosts",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
