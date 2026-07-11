from __future__ import annotations

import argparse
from pathlib import Path

from .cache import write_cache
from .config import DEFAULT_SUBREDDITS, RedditConfig
from .reddit import build_client, fetch_recent
from .report import write_reports


def parser() -> argparse.ArgumentParser:
    command = argparse.ArgumentParser(
        description="Track read-only AI frontier discussions across Reddit communities."
    )
    command.add_argument("--subreddits", nargs="+", default=list(DEFAULT_SUBREDDITS))
    command.add_argument("--limit", type=int, default=50)
    command.add_argument("--output", type=Path, default=Path("output"))
    return command


def main() -> int:
    args = parser().parse_args()
    if not 1 <= args.limit <= 100:
        raise SystemExit("--limit must be between 1 and 100")
    config = RedditConfig.from_environment()
    items = fetch_recent(build_client(config), args.subreddits, args.limit)
    write_cache(args.output / "cache.json", items)
    markdown_path, json_path = write_reports(args.output, items)
    print(f"Wrote {len(items)} items to {markdown_path} and {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
