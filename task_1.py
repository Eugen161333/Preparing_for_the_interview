class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self) -> bool:
        """Проверка стека на пустоту."""
        return len(self._items) == 0

    def push(self, item) -> None:
        """Добавляет новый элемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Удаляет верхний элемент стека и возвращает его.
        Вызывает IndexError, если стек пуст."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент стека, не удаляя его.
        Вызывает IndexError, если стек пуст."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)


if __name__ == "__main__":
    s = Stack()

    print("Пустой стек:")
    print("  is_empty:", s.is_empty())       # True
    print("  size:", s.size())               # 0

    s.push(10)
    s.push(20)
    s.push(30)

    print("\nПосле трёх push:")
    print("  is_empty:", s.is_empty())       # False
    print("  size:", s.size())               # 3
    print("  peek:", s.peek())               # 30
    print("  pop:", s.pop())                 # 30
    print("  size после pop:", s.size())     # 2

    print("\nВынимаем всё:")
    print("  pop:", s.pop())                 # 20
    print("  pop:", s.pop())                 # 10
    print("  is_empty:", s.is_empty())       # True

    # Исключение (раскомментировать, чтобы увидеть):
    # s.pop()  # IndexError: pop from empty stack
