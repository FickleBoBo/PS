import math
import sys

input = sys.stdin.readline

MAX = 1_000_000


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


is_prime = sieve(MAX)

t = int(input())
for _ in range(t):
    n = int(input())

    cnt = 0
    for i in range(2, n // 2 + 1):
        if is_prime[i] and is_prime[n - i]:
            cnt += 1

    print(cnt)
