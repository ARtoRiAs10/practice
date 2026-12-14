import random

import pytest

from dsa.structures import BinarySearchTree, LinkedList, MinHeap, Queue, Stack


def test_stack_lifo_and_empty_errors():
    s = Stack()
    assert not s and len(s) == 0
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and len(s) == 2
    assert [s.pop(), s.pop()] == [2, 1]


def test_queue_fifo_and_empty_errors():
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()
    q.enqueue("a")
    q.enqueue("b")
    assert q.peek() == "a"
    assert [q.dequeue(), q.dequeue()] == ["a", "b"]
    assert not q


def test_linked_list_operations():
    ll = LinkedList([1, 2, 3])
    assert ll.to_list() == [1, 2, 3] and len(ll) == 3
    ll.append(4)
    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3, 4]
    assert 3 in ll and 99 not in ll
    assert ll.remove(0) is True and ll.remove(4) is True and ll.remove(99) is False
    assert ll.to_list() == [1, 2, 3] and len(ll) == 3


def test_bst_insert_contains_inorder():
    bst = BinarySearchTree()
    for v in [5, 3, 8, 1, 4, 7, 9]:
        assert bst.insert(v) is True
    assert bst.insert(5) is False  # duplicate ignored
    assert len(bst) == 7
    assert list(bst.inorder()) == [1, 3, 4, 5, 7, 8, 9]
    assert 4 in bst and 6 not in bst


def test_bst_degenerate_still_works():
    bst = BinarySearchTree()
    for v in range(500):  # sorted insert -> degenerate chain, iterative must cope
        bst.insert(v)
    assert len(bst) == 500 and 499 in bst


def test_minheap_pops_in_order():
    rng = random.Random(7)
    data = [rng.randint(0, 1000) for _ in range(100)]
    heap = MinHeap(data)
    assert [heap.pop() for _ in range(len(data))] == sorted(data)
    with pytest.raises(IndexError):
        heap.pop()
