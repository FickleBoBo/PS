import math
import sys

input = sys.stdin.readline

MAX = 7_368_787


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


k = int(input())
is_prime = sieve(MAX)
cnt = 0

for i in range(2, MAX + 1):
    if is_prime[i]:
        cnt += 1

    if cnt == k:
        print(i)
        break
