from __future__ import annotations

import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def write_reports(output_dir: Path, items: list[dict[str, Any]]) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "latest.json"
    markdown_path = output_dir / "latest.md"
    generated_at = datetime.now(UTC).isoformat()

    json_path.write_text(
        json.dumps({"generated_at": generated_at, "items": items}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    counts = Counter(topic for item in items for topic in item["topics"])
    lines = [
        "# Local Model Deployment Watch",
        "",
        f"Generated: `{generated_at}`",
        "",
        "## Topic summary",
        "",
    ]
    lines.extend(f"- {topic}: {count}" for topic, count in counts.most_common())
    lines.extend(["", "## Recent discussions", ""])
    for item in items:
        topics = ", ".join(item["topics"])
        lines.extend(
            [
                f"### [{item['title']}]({item['permalink']})",
                "",
                f"- Community: r/{item['subreddit']}",
                f"- Topics: {topics}",
                f"- Created: {item['created_at']}",
                f"- Score/comments: {item['score']}/{item['comment_count']}",
                "",
            ]
        )
    markdown_path.write_text("\n".join(lines), encoding="utf-8")
    return markdown_path, json_path

