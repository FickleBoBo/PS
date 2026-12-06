import sys

input = sys.stdin.readline

arr = list(map(int, input().split()))

ans = 1
while True:
    cnt = 0
    for x in arr:
        if ans % x == 0:
            cnt += 1

    if cnt >= 3:
        break
    ans += 1

print(ans)
