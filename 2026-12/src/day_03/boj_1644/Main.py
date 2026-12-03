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


n = int(input())

if n == 1:
    print(0)
    sys.exit()

is_prime = sieve(n)
primes = [i for i in range(2, n + 1) if is_prime[i]]

l, r = 0, 0
total = 0
cnt = 0

while True:
    if total < n:
        total += primes[r]
        r += 1
    else:
        if total == n:
            cnt += 1
        total -= primes[l]
        l += 1

    if r == len(primes) and total < n:
        break

print(cnt)
