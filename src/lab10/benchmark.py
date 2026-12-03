from time import perf_counter
from .structures import Stack, Queue
from .linked_list import SinglyLinkedList


def benchmark(n):
    stack = Stack()
    queue = Queue()
    linked = SinglyLinkedList()
    array = []

    for i in range(n):
        stack.push(i)
        queue.enqueue(i)
        linked.append(i)
        array.append(i)

    start = perf_counter()

    for i in range(n):
        stack.pop()

    stack_time = perf_counter() - start

    start = perf_counter()

    for i in range(n):
        queue.dequeue()

    queue_time = perf_counter() - start

    start = perf_counter()

    for i in range(n):
        linked.remove_at(0)

    linked_time = perf_counter() - start

    start = perf_counter()

    for i in range(n):
        array.pop(0)

    array_time = perf_counter() - start

    print(
        f"{n:<10}"
        f"{stack_time:<14.6f}"
        f"{queue_time:<14.6f}"
        f"{linked_time:<14.6f}"
        f"{array_time:<14.6f}"
    )


if __name__ == "__main__":
    print(
        f"{'N':<10}"
        f"{'Stack':<14}"
        f"{'Queue':<14}"
        f"{'Linked List':<14}"
        f"{'List pop(0)':<14}"
    )

    for n in [1000, 10000, 50000]:
        benchmark(n)