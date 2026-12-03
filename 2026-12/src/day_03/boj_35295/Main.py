import math
import sys

input = sys.stdin.readline

MAX = 1000


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


n = int(input())
arr = sorted(map(int, input().split()))

is_prime = sieve(MAX)

x = arr[n - 2]
y = arr[n - 1]
if x == 1 and is_prime[y]:
    print("NO")
else:
    print("YES")
    print(2)
    print(x, y)
