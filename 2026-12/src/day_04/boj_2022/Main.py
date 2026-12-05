import math
import sys

input = sys.stdin.readline


def lower_bound(x, y, c):
    lo, hi = 0, min(x, y)
    while hi - lo > 1e-3:
        mid = (lo + hi) / 2

        h1 = math.sqrt(x * x - mid * mid)
        h2 = math.sqrt(y * y - mid * mid)

        if c < h1 * h2 / (h1 + h2):
            lo = mid
        else:
            hi = mid

    return lo


x, y, c = map(float, input().split())
print(lower_bound(x, y, c))
