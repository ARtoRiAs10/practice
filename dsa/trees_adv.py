"""Advanced trees: segment tree, Fenwick (BIT), Trie, DSU (CF 1600–2000 staples)."""

from __future__ import annotations


class SegmentTree:
    """Iterative size-power-of-two segment tree for range sum queries
    with point updates. Build O(n), query/update O(log n)."""

    def __init__(self, data: list[int]):
        if not data:
            raise ValueError("SegmentTree needs at least one element")
        self._n = 1
        while self._n < len(data):
            self._n *= 2
        self._tree = [0] * (2 * self._n)
        self._tree[self._n : self._n + len(data)] = data
        for i in range(self._n - 1, 0, -1):
            self._tree[i] = self._tree[2 * i] + self._tree[2 * i + 1]
        self._size = len(data)

    def update(self, idx: int, value: int) -> None:
        if not 0 <= idx < self._size:
            raise IndexError("index out of range")
        pos = idx + self._n
        self._tree[pos] = value
        pos //= 2
        while pos:
            self._tree[pos] = self._tree[2 * pos] + self._tree[2 * pos + 1]
            pos //= 2

    def range_sum(self, lo: int, hi: int) -> int:
        """Sum over inclusive [lo, hi]."""
        if lo > hi or lo < 0 or hi >= self._size:
            raise IndexError("range out of bounds")
        lo += self._n
        hi += self._n
        total = 0
        while lo <= hi:
            if lo % 2 == 1:
                total += self._tree[lo]
                lo += 1
            if hi % 2 == 0:
                total += self._tree[hi]
                hi -= 1
            lo //= 2
            hi //= 2
        return total


class FenwickTree:
    """Binary indexed tree: prefix sums with point updates. O(log n)."""

    def __init__(self, n: int):
        if n < 1:
            raise ValueError("n must be >= 1")
        self._n = n
        self._bit = [0] * (n + 1)

    def add(self, idx: int, delta: int) -> None:
        """Add delta at 0-based idx."""
        i = idx + 1
        while i <= self._n:
            self._bit[i] += delta
            i += i & -i

    def prefix_sum(self, idx: int) -> int:
        """Sum over [0..idx] inclusive; idx<0 -> 0."""
        if idx < 0:
            return 0
        i = idx + 1
        total = 0
        while i > 0:
            total += self._bit[i]
            i -= i & -i
        return total

    def range_sum(self, lo: int, hi: int) -> int:
        return self.prefix_sum(hi) - self.prefix_sum(lo - 1)


class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children: dict[str, _TrieNode] = {}
        self.is_end = False


class Trie:
    """Prefix trie: insert / search / starts_with in O(word length)."""

    def __init__(self):
        self._root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _TrieNode())
        node.is_end = True

    def _walk(self, prefix: str) -> _TrieNode | None:
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


class DSU:
    """Disjoint-set union with path compression + union by rank. ~O(α(n))."""

    def __init__(self, n: int):
        if n < 1:
            raise ValueError("n must be >= 1")
        self._parent = list(range(n))
        self._rank = [0] * n

    def find(self, x: int) -> int:
        parent = self._parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        """Merge sets; False if already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self._rank[ra] < self._rank[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        if self._rank[ra] == self._rank[rb]:
            self._rank[ra] += 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)
