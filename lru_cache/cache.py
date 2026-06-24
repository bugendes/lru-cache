"""LRU (Least Recently Used) Cache.

Combines a hash map for O(1) lookup with a doubly-linked list for O(1)
eviction ordering. On access, the node moves to the front (most recent).
On eviction, the tail node (least recent) is removed.

This is the classic interview problem "LRU Cache" (LeetCode 146).

Time complexity:
  - get: O(1)
  - put: O(1)

Space complexity: O(capacity)

Used in: CPU caches, database buffer pools, CDN caching, OS page replacement.
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class _Node(Generic[K, V]):
    """Doubly-linked list node."""
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: K, value: V) -> None:
        self.key = key
        self.value = value
        self.prev: Optional[_Node[K, V]] = None
        self.next: Optional[_Node[K, V]] = None


class LRUCache(Generic[K, V]):
    """Least Recently Used cache with O(1) operations.

    Args:
        capacity: Maximum number of key-value pairs.
    """

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError(f"Capacity must be positive, got {capacity}")
        self._capacity = capacity
        self._cache: dict[K, _Node[K, V]] = {}

        # Sentinel nodes avoid edge cases
        self._head = _Node(None, None)   # most recent
        self._tail = _Node(None, None)   # least recent
        self._head.next = self._tail
        self._tail.prev = self._head

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def size(self) -> int:
        return len(self._cache)

    def _add_front(self, node: _Node[K, V]) -> None:
        """Insert node right after head (most recent position)."""
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    def _remove(self, node: _Node[K, V]) -> None:
        """Remove node from linked list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_front(self, node: _Node[K, V]) -> None:
        """Move existing node to most-recent position."""
        self._remove(node)
        self._add_front(node)

    def _evict(self) -> _Node[K, V]:
        """Remove and return the least recently used node."""
        node = self._tail.prev
        self._remove(node)
        return node

    def get(self, key: K) -> Optional[V]:
        """Retrieve value by key. Returns None if not found. Moves to front."""
        if key not in self._cache:
            return None
        node = self._cache[key]
        self._move_to_front(node)
        return node.value

    def put(self, key: K, value: V) -> None:
        """Insert or update a key-value pair. Evicts LRU if at capacity."""
        if key in self._cache:
            node = self._cache[key]
            node.value = value
            self._move_to_front(node)
        else:
            if len(self._cache) >= self._capacity:
                evicted = self._evict()
                del self._cache[evicted.key]
            node = _Node(key, value)
            self._cache[key] = node
            self._add_front(node)

    def delete(self, key: K) -> bool:
        """Remove a key. Returns True if it existed."""
        if key not in self._cache:
            return False
        node = self._cache.pop(key)
        self._remove(node)
        return True

    def contains(self, key: K) -> bool:
        return key in self._cache

    def clear(self) -> None:
        self._cache.clear()
        self._head.next = self._tail
        self._tail.prev = self._head

    def keys(self) -> list[K]:
        """Return keys in order from most to least recent."""
        result = []
        node = self._head.next
        while node != self._tail:
            result.append(node.key)
            node = node.next
        return result

    def __repr__(self) -> str:
        return f"LRUCache({self._capacity}) {self.keys()}"
