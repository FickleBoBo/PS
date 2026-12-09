import sys
from collections import Counter

input = sys.stdin.readline

l = int(input())
n = int(input())

arr = [0] * (1 + l)
ans1 = 0
mx = 0
for i in range(1, n + 1):
    s, e = map(int, input().split())

    if e - s + 1 > mx:
        mx = e - s + 1
        ans1 = i

    for j in range(s, e + 1):
        if arr[j] == 0:
            arr[j] = i

cnt = Counter(arr)

print(ans1)
print(max(range(1, n + 1), key=lambda i: cnt[i]))
