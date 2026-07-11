from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Iterable

import praw

from .classifier import classify
from .config import RedditConfig


def build_client(config: RedditConfig) -> praw.Reddit:
    client = praw.Reddit(
        client_id=config.client_id,
        client_secret=config.client_secret,
        user_agent=config.user_agent,
        check_for_async=False,
    )
    client.read_only = True
    return client


def fetch_recent(
    client: praw.Reddit, subreddits: Iterable[str], limit: int
) -> list[dict[str, Any]]:
    community = client.subreddit("+".join(subreddits))
    items: list[dict[str, Any]] = []
    for submission in community.new(limit=limit):
        text = f"{submission.title}\n{submission.selftext or ''}"
        items.append(
            {
                "id": submission.id,
                "subreddit": str(submission.subreddit),
                "title": submission.title,
                "excerpt": (submission.selftext or "")[:500],
                "permalink": f"https://www.reddit.com{submission.permalink}",
                "created_at": datetime.fromtimestamp(
                    submission.created_utc, tz=UTC
                ).isoformat(),
                "score": submission.score,
                "comment_count": submission.num_comments,
                "topics": classify(text),
            }
        )
    return items

