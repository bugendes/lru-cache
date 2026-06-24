"""Tests for LRUCache."""

import pytest
from lru_cache import LRUCache


class TestLRUCache:
    def test_basic(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        cache.put(2, "b")
        assert cache.get(1) == "a"
        assert cache.get(2) == "b"

    def test_eviction(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.put(3, "c")  # evicts key 1
        assert cache.get(1) is None
        assert cache.get(2) == "b"
        assert cache.get(3) == "c"

    def test_access_refreshes(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.get(1)       # 1 becomes most recent
        cache.put(3, "c")  # evicts 2 (least recent)
        assert cache.get(2) is None
        assert cache.get(1) == "a"

    def test_update(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        cache.put(1, "updated")
        assert cache.get(1) == "updated"
        assert cache.size == 1

    def test_capacity(self):
        cache = LRUCache(3)
        assert cache.capacity == 3

    def test_delete(self):
        cache = LRUCache(2)
        cache.put(1, "a")
        assert cache.delete(1) is True
        assert cache.get(1) is None
        assert cache.delete(1) is False

    def test_contains(self):
        cache = LRUCache(2)
        cache.put("x", 10)
        assert cache.contains("x")
        assert not cache.contains("y")

    def test_keys_order(self):
        cache = LRUCache(3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        cache.get("a")  # refresh a
        assert cache.keys() == ["a", "c", "b"]

    def test_invalid_capacity(self):
        with pytest.raises(ValueError):
            LRUCache(0)

    def test_clear(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.clear()
        assert cache.size == 0
        assert cache.get(1) is None
