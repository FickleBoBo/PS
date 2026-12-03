import math
import sys

input = sys.stdin.readline
out = []

MAX = 123456 * 2


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


is_prime = sieve(MAX)

while True:
    n = int(input())
    if n == 0:
        break

    out.append(sum(is_prime[n + 1 : 2 * n + 1]))

print("\n".join(map(str, out)))
