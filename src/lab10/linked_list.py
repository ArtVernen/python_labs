class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
        else:
            self.tail.next = node

        self.tail = node
        self._size += 1

    def prepend(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node

        if self.tail is None:
            self.tail = node

        self._size += 1

    def insert(self, idx, value):
        if idx < 0 or idx > self._size:
            raise IndexError("Неверный индекс")

        if idx == 0:
            self.prepend(value)
            return

        if idx == self._size:
            self.append(value)
            return

        current = self.head

        for i in range(idx - 1):
            current = current.next

        node = Node(value)
        node.next = current.next
        current.next = node

        self._size += 1

    def remove_at(self, idx):
        if idx < 0 or idx >= self._size:
            raise IndexError("Неверный индекс")

        if idx == 0:
            self.head = self.head.next

            if self.head is None:
                self.tail = None
        else:
            current = self.head

            for i in range(idx - 1):
                current = current.next

            if current.next is self.tail:
                self.tail = current

            current.next = current.next.next

        self._size -= 1

    def __iter__(self):
        current = self.head

        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"SinglyLinkedList({list(self)})"