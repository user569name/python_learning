#Очередь с приоритетом
class PriorityQueue:
    def __init__(self):
        self._heap = []  # список пар [priority, item]

    # вспомогательные операции 
    def _sift_up(self, i):
        """Поднять элемент вверх, пока он меньше родителя."""
        while i > 0:
            parent = (i - 1) // 2
            if self._heap[i][0] < self._heap[parent][0]:
                self._heap[i], self._heap[parent] = self._heap[parent], self._heap[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        """Опустить элемент вниз, пока он больше одного из детей."""
        n = len(self._heap)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < n and self._heap[left][0] < self._heap[smallest][0]:
                smallest = left
            if right < n and self._heap[right][0] < self._heap[smallest][0]:
                smallest = right

            if smallest == i:
                break
            self._heap[i], self._heap[smallest] = self._heap[smallest], self._heap[i]
            i = smallest

    # публичный API
    def push(self, item, priority):
        """Добавить элемент. O(log n)."""
        self._heap.append([priority, item])
        self._sift_up(len(self._heap) - 1)

    def pop(self):
        """Извлечь элемент с наивысшим приоритетом. O(log n)."""
        if not self._heap:
            raise IndexError("pop from empty priority queue")
        if len(self._heap) == 1:
            return tuple(self._heap.pop())
        top = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._sift_down(0)
        return tuple(top)

    def peek(self):
        if not self._heap:
            raise IndexError("peek from empty priority queue")
        return tuple(self._heap[0])

    def is_empty(self):
        return not self._heap

    def size(self):
        return len(self._heap)

    def __repr__(self):
        return f"PriorityQueue({self._heap})"


# --- Пример ---
pq = PriorityQueue()
pq.push("позвонить маме", 3)
pq.push("сделать домашку", 1)
pq.push("сходить в магазин", 2)
pq.push("оплатить счета", 1)

print(pq.peek())  # (1, 'сделать домашку') — или 'оплатить счета' в зависимости от порядка

while not pq.is_empty():
    pr, item = pq.pop()
    print(pr, item)
# 1 сделать домашку
# 1 оплатить счета
# 2 сходить в магазин
# 3 позвонить маме