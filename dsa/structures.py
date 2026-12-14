"""Core data structures: Stack, Queue, LinkedList, BinarySearchTree, MinHeap."""

from __future__ import annotations

import heapq
from collections import deque
from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)


class Queue(Generic[T]):
    def __init__(self) -> None:
        self._items: deque[T] = deque()

    def enqueue(self, item: T) -> None:
        self._items.append(item)

    def dequeue(self) -> T:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek from empty queue")
        return self._items[0]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)


class _Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T):
        self.value = value
        self.next: _Node[T] | None = None


class LinkedList(Generic[T]):
    """Singly linked list with O(1) append/prepend via tail pointer."""

    def __init__(self, items=()):
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._len = 0
        for item in items:
            self.append(item)

    def append(self, item: T) -> None:
        node = _Node(item)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._len += 1

    def prepend(self, item: T) -> None:
        node = _Node(item)
        node.next = self._head
        self._head = node
        if self._tail is None:
            self._tail = node
        self._len += 1

    def remove(self, item: T) -> bool:
        prev: _Node[T] | None = None
        cur = self._head
        while cur is not None:
            if cur.value == item:
                if prev is None:
                    self._head = cur.next
                else:
                    prev.next = cur.next
                if cur is self._tail:
                    self._tail = prev
                self._len -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def __contains__(self, item: T) -> bool:
        cur = self._head
        while cur is not None:
            if cur.value == item:
                return True
            cur = cur.next
        return False

    def __iter__(self) -> Iterator[T]:
        cur = self._head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __len__(self) -> int:
        return self._len

    def to_list(self) -> list[T]:
        return list(self)


class _TreeNode(Generic[T]):
    __slots__ = ("value", "left", "right")

    def __init__(self, value: T):
        self.value = value
        self.left: _TreeNode[T] | None = None
        self.right: _TreeNode[T] | None = None


class BinarySearchTree(Generic[T]):
    """Iterative BST (no recursion-depth failures on degenerate trees)."""

    def __init__(self) -> None:
        self._root: _TreeNode[T] | None = None
        self._len = 0

    def insert(self, value: T) -> bool:
        """Insert; False if already present."""
        if self._root is None:
            self._root = _TreeNode(value)
            self._len += 1
            return True
        node = self._root
        while True:
            if value == node.value:
                return False
            if value < node.value:
                if node.left is None:
                    node.left = _TreeNode(value)
                    self._len += 1
                    return True
                node = node.left
            else:
                if node.right is None:
                    node.right = _TreeNode(value)
                    self._len += 1
                    return True
                node = node.right

    def __contains__(self, value: T) -> bool:
        node = self._root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def inorder(self) -> Iterator[T]:
        stack: list[_TreeNode[T]] = []
        node = self._root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.value
            node = node.right

    def __len__(self) -> int:
        return self._len


class MinHeap(Generic[T]):
    """Priority queue wrapping heapq with named operations."""

    def __init__(self, items=()):
        self._heap: list[T] = list(items)
        heapq.heapify(self._heap)

    def push(self, item: T) -> None:
        heapq.heappush(self._heap, item)

    def pop(self) -> T:
        if not self._heap:
            raise IndexError("pop from empty heap")
        return heapq.heappop(self._heap)

    def peek(self) -> T:
        if not self._heap:
            raise IndexError("peek from empty heap")
        return self._heap[0]

    def __len__(self) -> int:
        return len(self._heap)


# ── Linked-list & heap classics ─────────────────────────────────────────────


def reverse_linked_list(head: _Node[T] | None) -> _Node[T] | None:
    prev: _Node[T] | None = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev


def has_cycle(head: _Node[T] | None) -> bool:
    """Floyd's tortoise-and-hare cycle detection. O(n)/O(1)."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next  # type: ignore[union-attr]
        if slow is fast:
            return True
    return False


def kth_largest(nums: list[int], k: int) -> int:
    """k-th largest via a size-k min-heap. O(n log k)."""
    if k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")
    heap: list[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """k most frequent elements (any order among ties at the boundary)."""
    if k < 1 or k > len(set(nums)):
        raise ValueError("k must satisfy 1 <= k <= #distinct")
    from collections import Counter

    counts = Counter(nums)
    heap: list[tuple[int, int]] = []
    for value, freq in counts.items():
        heapq.heappush(heap, (freq, value))
        if len(heap) > k:
            heapq.heappop(heap)
    return [v for _, v in heap]
