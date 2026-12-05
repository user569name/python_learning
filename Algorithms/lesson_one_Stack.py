#Создание стека
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        """Добавить элемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Удалить и вернуть верхний элемент."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Посмотреть верхний элемент, не удаляя его."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        """Проверить, пуст ли стек."""
        return len(self._items) == 0

    def size(self):
        """Количество элементов в стеке."""
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"


# --- Пример использования ---
if __name__ == "__main__":
    s = Stack()

    s.push("a")
    s.push("b")
    s.push("c")
    print(s)              # Stack(['a', 'b', 'c'])

    print(s.peek())       # c
    print(s.pop())        # c
    print(s.pop())        # b
    print(s)              # Stack(['a'])
    print(s.size())       # 1
    print(s.is_empty())   # False