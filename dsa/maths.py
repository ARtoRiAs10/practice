"""Number theory & maths (CF math/number-theory tags, ≤2000 patterns)."""

from __future__ import annotations

import math


def gcd(a: int, b: int) -> int:
    return math.gcd(a, b)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """(g, x, y) with ax+by=g=gcd(a,b)."""
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = extended_gcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def mod_pow(base: int, exp: int, mod: int) -> int:
    """(base**exp) % mod by squaring. mod>0, exp>=0 required."""
    if mod <= 0:
        raise ValueError("mod must be positive")
    if exp < 0:
        raise ValueError("exp must be >= 0 (use modular inverse separately)")
    return pow(base, exp, mod)


def sieve_primes(n: int) -> list[int]:
    """All primes <= n via Eratosthenes. O(n log log n)."""
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start : n + 1 : step] = b"\x00" * ((n - start) // step + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def prime_factorization(n: int) -> dict[int, int]:
    """{prime: exponent} for n>=1 ({} for n==1). Trial division by sieve primes."""
    if n < 1:
        raise ValueError("n must be >= 1")
    out: dict[int, int] = {}
    m = n
    p = 2
    while p * p <= m:
        while m % p == 0:
            out[p] = out.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2  # after 2, odd only
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def binomial(n: int, k: int) -> int:
    """Exact C(n,k) via multiplicative formula (integers throughout)."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def divisors(n: int) -> list[int]:
    """All positive divisors of n, sorted."""
    if n < 1:
        raise ValueError("n must be >= 1")
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]
