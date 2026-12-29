
# https://leetcode.com/problems/lru-cache/
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next, self.prev = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # doubly linked list with lru and mru bookends
        self.lru, self.mru = Node(0, 0), Node(0, 0)
        self.lru.next = self.mru
        self.mru.prev = self.lru

    # insert at mru
    def insert(self, node):
        temp = self.mru.prev
        temp.next = node
        node.prev = temp
        node.next = self.mru
        self.mru.prev = node
    
    # remove any node (for updating pos as well not just evicting)
    def remove(self, node):
        left, right = node.prev, node.next
        left.next = right
        right.prev = left
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity:
            del self.cache[self.lru.next.key]
            self.remove(self.lru.next)


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)