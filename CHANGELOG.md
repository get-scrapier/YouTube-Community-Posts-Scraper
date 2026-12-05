# Changelog

All notable changes to `scrapier-youtube-community-posts` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `youtube-community-posts` endpoint.

### Added

- `YoutubeCommunityPosts` and `AsyncYoutubeCommunityPosts`, with identical surfaces.
- `community_posts`, `iter_community_posts` and `community_posts_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-youtube-community-posts` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `channel` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``attachment_type`` decides which other fields are populated.** A
text post has no ``images``, a poll has ``poll_choices`` and usually no
``images``, and a video share has ``video_thumbnail``. Branch on
``attachment_type`` rather than testing each field for truthiness.

- **``poll_choices`` is the interesting field here.** YouTube publishes
poll results publicly, so a creator's polls are a free read on their
audience's preferences -- and this is the only endpoint in this family
that returns them.

- ``like_count`` is present but there is no view count: YouTube does not
publish one for community posts.

[0.1.0]: https://github.com/devscraper-007/scrapier-youtube-community-posts/releases/tag/v0.1.0
