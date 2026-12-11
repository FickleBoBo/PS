import sys

input = sys.stdin.readline

n = int(input())
arr = [tuple(map(int, input().split())) for _ in range(n)]
arr.sort(key=lambda x: (x[1], x[0]))

prv, cnt = 0, 0
for s, e in arr:
    if s < prv:
        continue
    prv = e
    cnt += 1

print(cnt)
