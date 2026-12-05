#Связанные списки
class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    # --- добавление ---
    def append(self, value):
        """Добавить в конец. O(n)."""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self._size += 1

    def prepend(self, value):
        """Добавить в начало. O(1)."""
        self.head = Node(value, self.head)
        self._size += 1

    def insert_after(self, target, value):
        """Вставить после узла со значением target. O(n)."""
        current = self.head
        while current:
            if current.value == target:
                current.next = Node(value, current.next)
                self._size += 1
                return True
            current = current.next
        return False

    # --- удаление ---
    def remove(self, value):
        """Удалить первое вхождение. O(n)."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return True

        current = self.head
        while current.next:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    # --- поиск и доступ ---
    def find(self, value):
        current = self.head
        while current:
            if current.value == value:
                return current
            current = current.next
        return None

    def __contains__(self, value):
        return self.find(value) is not None

    def __len__(self):
        return self._size

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next

    def __repr__(self):
        return " -> ".join(map(str, self)) + " -> None"


# --- Пример ---
lst = SinglyLinkedList()
lst.append(10)
lst.append(20)
lst.append(30)
lst.prepend(5)
print(lst)              # 5 -> 10 -> 20 -> 30 -> None

lst.insert_after(10, 15)
print(lst)              # 5 -> 10 -> 15 -> 20 -> 30 -> None

lst.remove(15)
print(lst)              # 5 -> 10 -> 20 -> 30 -> None

print(20 in lst)        # True
print(len(lst))         # 4
print(list(lst))        # [5, 10, 20, 30]