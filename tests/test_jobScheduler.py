"""Tests for Scheduled job retry with backoff."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from jobScheduler import JobScheduler
from retryPolicy import RetryPolicy

class TestMain:
    def test_basic(self):
        obj = JobScheduler()
        assert obj.process({"key": "val"}) is not None
    def test_empty(self):
        obj = JobScheduler()
        assert obj.process(None) is None
    def test_stats(self):
        obj = JobScheduler()
        obj.process({"x": 1})
        assert obj.get_stats()["processed"] == 1

class TestSupport:
    def test_basic(self):
        obj = RetryPolicy()
        assert obj.process({"key": "val"}) is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
