import pytest

from local_model_tracker.config import RedditConfig


def test_missing_environment_is_reported(monkeypatch):
    for name in ("REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET", "REDDIT_USER_AGENT"):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(ValueError, match="REDDIT_CLIENT_ID"):
        RedditConfig.from_environment()

