from __future__ import annotations

import os
from dataclasses import dataclass


DEFAULT_SUBREDDITS = (
    "MachineLearning",
    "LocalLLaMA",
    "artificial",
    "singularity",
    "OpenAI",
    "ClaudeAI",
    "StableDiffusion",
    "comfyui",
    "Ollama",
    "LocalAI",
)


@dataclass(frozen=True)
class RedditConfig:
    client_id: str
    client_secret: str
    user_agent: str

    @classmethod
    def from_environment(cls) -> "RedditConfig":
        values = {
            "client_id": os.getenv("REDDIT_CLIENT_ID", "").strip(),
            "client_secret": os.getenv("REDDIT_CLIENT_SECRET", "").strip(),
            "user_agent": os.getenv("REDDIT_USER_AGENT", "").strip(),
        }
        missing = [name.upper() for name, value in values.items() if not value]
        if missing:
            names = ", ".join(f"REDDIT_{name}" for name in missing)
            raise ValueError(f"Missing required environment variables: {names}")
        return cls(**values)
