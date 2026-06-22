#!/usr/bin/env python3
"""O(1) LRU Cache using doubly-linked list + hashmap."""
import time, random

class Node:
    __slots__ = ["key", "value", "prev", "next"]
    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache: return -1
        node = self.cache[key]
        self._remove(node)
        self._add_front(node)
        return node.value

    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self._add_front(node)
        if len(self.cache) > self.cap:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]

    def keys(self):
        result, node = [], self.head.next
        while node != self.tail:
            result.append(node.key)
            node = node.next
        return result

if __name__ == "__main__":
    cache = LRUCache(5)
    ops = [("put",1,"a"),("put",2,"b"),("put",3,"c"),("get",1),
           ("put",4,"d"),("put",5,"e"),("get",3),("put",6,"f")]
    print("LRU Cache (cap=5)")
    for op in ops:
        if op[0] == "put":
            cache.put(op[1], op[2])
            print(f"  put({op[1]},{op[2]}) -> {cache.keys()}")
        else:
            print(f"  get({op[1]}) = {cache.get(op[1])} -> {cache.keys()}")
    c = LRUCache(1000)
    t0 = time.time()
    for i in range(100000):
        c.put(i, i*2)
        c.get(random.randint(0, i))
    print(f"\n100K ops: {time.time()-t0:.3f}s")\n