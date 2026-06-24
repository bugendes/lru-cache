# LRU Cache

An O(1) least-recently-used cache combining a hash map with a doubly-linked list. When the cache reaches capacity, the least recently accessed entry is evicted.

## How It Works

Two data structures work together:

1. **Hash map** (`key → node`): Provides O(1) lookup by key.
2. **Doubly-linked list** (sentinel-headed): Maintains access order. Most recent at the head, least recent at the tail.

On `get(key)`: look up the node in O(1), move it to the head, return its value.

On `put(key, value)`: if key exists, update and move to head. If new, insert at head. If at capacity, remove the tail node (LRU) first.

Sentinel (dummy) head and tail nodes eliminate null checks — the list is never empty, simplifying all pointer operations.

## Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| get       | O(1) | Hash lookup + linked list move |
| put       | O(1) | Hash insert + linked list insert + optional evict |
| delete    | O(1) | Hash remove + linked list remove |

Space: O(capacity) — at most `capacity` nodes stored.

## Applications

**CPU Caches (L1/L2/L3):** Hardware caches use LRU approximations (pseudo-LRU, N-way associative) to decide which cache line to evict when a new block is loaded.

**Database Buffer Pools:** PostgreSQL, MySQL, and Oracle use LRU variants to keep frequently accessed pages in memory, evicting cold pages to disk.

**CDN / Web Caching:** Content delivery networks cache popular assets. LRU ensures the most requested content stays in the edge cache.

**OS Page Replacement:** The clock algorithm (an LRU approximation) decides which memory pages to swap to disk under memory pressure.

**Memoization:** Bounded memoization caches the N most recent function results, preventing unbounded memory growth.
