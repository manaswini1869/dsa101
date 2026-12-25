class Node:
    def __init__(self, key, val):
        self.val = val
        self.key = key
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)

        self.head.next = self.tail
        self.tail.prev = self.head

        self.tracker = {}

    def _add_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev


    def get(self, key: int) -> int:
        if key in self.tracker:

            temp = self.tracker[key]
            self._remove(temp)
            self._add_front(temp)
            return temp.val

        return -1


    def put(self, key: int, value: int) -> None:

        if key in self.tracker:
            node = self.tracker[key]
            node.val = value
            self._remove(node)
            self._add_front(node)
            return

        if len(self.tracker) == self.capacity:
            node = self.tail.prev
            self._remove(node)
            del self.tracker[node.key]

        node = Node(key, value)
        self.tracker[key] = node
        self._add_front(node)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)