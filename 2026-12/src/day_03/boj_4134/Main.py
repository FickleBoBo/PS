import math
import sys

input = sys.stdin.readline
out = []

t = int(input())
for _ in range(t):
    n = int(input())
    if n <= 1:
        out.append(2)
        continue

    while True:
        is_prime = True
        for i in range(2, math.isqrt(n) + 1):
            if n % i == 0:
                is_prime = False
                n += 1
                break

        if is_prime:
            break

    out.append(n)

print("\n".join(map(str, out)))
