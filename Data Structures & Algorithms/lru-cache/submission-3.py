class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.front, self.end = Node(0, 0), Node(0, 0)
        self.front.next, self.end.prev = self.end, self.front

    def remove(self, node):
        left, right = node.prev, node.next
        left.next, right.prev = right, left

    def insert(self, node):
        left, right = self.end.prev, self.end
        left.next = right.prev = node
        node.next, node.prev = right, left

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        
        if len(self.cache) > self.capacity:
            lru = self.front.next
            self.remove(lru)
            del self.cache[lru.key]
