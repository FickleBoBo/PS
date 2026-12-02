import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    stack = []
    flag = True

    s = input().rstrip()
    for c in s:
        if c == "(":
            stack.append(c)
        else:
            if not stack:
                flag = False
                break
            else:
                stack.pop()

    if stack:
        flag = False

    print("YES" if flag else "NO")
