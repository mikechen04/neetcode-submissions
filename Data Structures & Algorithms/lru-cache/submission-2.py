class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.nxt, self.prev = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.front, self.end = Node(0, 0), Node(0, 0)
        self.front.nxt, self.end.prev = self.end, self.front
    
    def remove(self, node):
        before, after = node.prev, node.nxt
        before.nxt, after.prev = after, before
    
    def insert(self, node):
        last = self.end.prev
        last.nxt = node
        self.end.prev = node
        node.nxt, node.prev = self.end, last

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
              node = self.cache[key]  
              self.remove(node)  
        
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity:
            node = self.front.nxt
            self.remove(node)
            del self.cache[node.key]
