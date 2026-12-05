#Очередь
class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)  # O(n)!

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({self._items})"


q = Queue()
q.enqueue("a")
q.enqueue("b")
q.enqueue("c")
print(q)             # Queue(['a', 'b', 'c'])
print(q.dequeue())   # a
print(q.peek())      # b
print(q)             # Queue(['b', 'c'])