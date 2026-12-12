import sys
from collections import Counter

input = sys.stdin.readline

n = int(input())

cnt = Counter(input().rstrip() for _ in range(n))
cnt.subtract(input().rstrip() for _ in range(n - 1))

for k, v in cnt.items():
    if v == 1:
        print(k)
        break
