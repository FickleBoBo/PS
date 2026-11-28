import sys

input = sys.stdin.readline

n, m = map(int, input().split())
arr = sorted(map(int, input().split()))

ans = 0
for i in range(n - 2):
    for j in range(i + 1, n - 1):
        for k in range(j + 1, n):
            total = arr[i] + arr[j] + arr[k]
            if total > m:
                break
            ans = max(ans, total)

print(ans)
