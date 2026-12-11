import sys

input = sys.stdin.readline

ans = []
for i in range(1, 6):
    s = input().rstrip()
    if "FBI" in s:
        ans.append(i)

if ans:
    print(*ans)
else:
    print("HE GOT AWAY!")
