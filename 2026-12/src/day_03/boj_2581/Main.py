import math
import sys

input = sys.stdin.readline


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


m = int(input())
n = int(input())

total = 0
mn = n
is_prime = sieve(n)

for i in range(m, n + 1):
    if is_prime[i]:
        total += i
        mn = min(mn, i)

if total == 0:
    print(-1)
else:
    print(total)
    print(mn)
