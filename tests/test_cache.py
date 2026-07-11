from datetime import UTC, datetime, timedelta

from local_model_tracker.cache import read_fresh_cache, write_cache


def test_cache_expires_after_48_hours(tmp_path):
    path = tmp_path / "cache.json"
    start = datetime(2026, 1, 1, tzinfo=UTC)
    write_cache(path, [{"id": "abc"}], now=start)

    assert read_fresh_cache(path, now=start + timedelta(hours=47)) == [{"id": "abc"}]
    assert read_fresh_cache(path, now=start + timedelta(hours=49)) is None
    assert not path.exists()

