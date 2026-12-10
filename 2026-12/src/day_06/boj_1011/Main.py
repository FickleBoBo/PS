import math
import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    x, y = map(int, input().split())

    n = math.isqrt(y - x)
    if y - x == n * n:
        print(2 * n - 1)
    elif y - x > n * (n + 1):
        print(2 * n + 1)
    else:
        print(2 * n)
