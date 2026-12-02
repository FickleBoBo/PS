import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    cnt = 0
    flag = True

    s = input().rstrip()
    for c in s:
        if c == "(":
            cnt += 1
        else:
            if cnt == 0:
                flag = False
                break
            else:
                cnt -= 1

    if cnt:
        flag = False

    print("YES" if flag else "NO")
