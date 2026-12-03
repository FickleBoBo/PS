import math
import sys

input = sys.stdin.readline

MAX = 100000


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


is_prime = sieve(MAX)
primes = [i for i in range(2, MAX + 1) if is_prime[i]]

t = int(input())
for _ in range(t):
    n = int(input())

    for p in primes:
        if p * p > n:
            break

        cnt = 0
        while n % p == 0:
            n //= p
            cnt += 1

        if cnt > 0:
            print(p, cnt)

    if n > 1:
        print(n, 1)
