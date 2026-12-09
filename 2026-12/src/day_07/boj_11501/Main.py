import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    input()
    arr = list(map(int, input().split()))

    ans = 0
    mx = 0
    for x in reversed(arr):
        mx = max(mx, x)
        ans += mx - x

    print(ans)
