import sys
from itertools import combinations

input = sys.stdin.readline

n, s = map(int, input().split())
arr = list(map(int, input().split()))

ans = 0
for i in range(1, n + 1):
    for seq in combinations(arr, i):
        if sum(seq) == s:
            ans += 1

print(ans)
