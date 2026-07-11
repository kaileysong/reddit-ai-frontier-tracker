from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any


MAX_CACHE_AGE = timedelta(hours=48)


def write_cache(path: Path, items: list[dict[str, Any]], now: datetime | None = None) -> None:
    timestamp = now or datetime.now(UTC)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"refreshed_at": timestamp.isoformat(), "items": items}
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def read_fresh_cache(path: Path, now: datetime | None = None) -> list[dict[str, Any]] | None:
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    refreshed_at = datetime.fromisoformat(payload["refreshed_at"])
    current = now or datetime.now(UTC)
    if current - refreshed_at > MAX_CACHE_AGE:
        path.unlink(missing_ok=True)
        return None
    return payload["items"]

