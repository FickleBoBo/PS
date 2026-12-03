import math
import sys

input = sys.stdin.readline

input()
arr = list(map(int, input().split()))

cnt = 0
for x in arr:
    flag = x != 1

    for i in range(2, math.isqrt(x) + 1):
        if x % i == 0:
            flag = False
            break

    if flag:
        cnt += 1

print(cnt)
