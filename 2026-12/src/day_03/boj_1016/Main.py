import math
import sys

input = sys.stdin.readline

mn, mx = map(int, input().split())
chk = [True] * (mx - mn + 1)

for i in range(2, math.isqrt(mx) + 1):
    sq = i * i
    q = (mn + sq - 1) // sq

    for j in range(sq * q, mx + 1, sq):
        chk[j - mn] = False

print(sum(chk))
