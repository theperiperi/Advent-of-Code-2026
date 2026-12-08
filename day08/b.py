from math import isqrt

from a import load, parse

OFFSET = 100000000000000


def char_at(seed, p):
    """0-indexed character of the infinite extended string."""
    m = len(seed)
    while p >= m:
        t = p - m  # L_n = m + n(n+1)/2 ; find smallest n with L_n > p
        n = max(1, (isqrt(8 * t + 1) - 1) // 2 - 1)
        while m + n * (n + 1) // 2 <= p:
            n += 1
        k = p - (m + (n - 1) * n // 2)  # offset within step n's appended block
        p = 2 * n - 2 - k  # source index (reversed copy of s[n-1 : 2n-1])
    return seed[p]


def b(seed, start, length):
    start += OFFSET
    return "".join(char_at(seed, start - 1 + i) for i in range(length))


if __name__ == "__main__":
    print(b(*parse(load())))
