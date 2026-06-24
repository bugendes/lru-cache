#!/usr/bin/env python3
"""LRU Cache demo."""

from lru_cache import LRUCache


def main():
    print("=== LRU Cache Demo ===
")

    cache = LRUCache(4)
    operations = [
        ("put", "a", 1), ("put", "b", 2), ("put", "c", 3), ("put", "d", 4),
        ("get", "a", None), ("put", "e", 5),  # evicts b
        ("get", "b", None), ("get", "c", None),
    ]

    for op in operations:
        if op[0] == "put":
            cache.put(op[1], op[2])
            print(f"  put({op[1]}, {op[2]}) -> keys={cache.keys()}")
        else:
            val = cache.get(op[1])
            print(f"  get({op[1]}) -> {val}, keys={cache.keys()}")


if __name__ == "__main__":
    main()
