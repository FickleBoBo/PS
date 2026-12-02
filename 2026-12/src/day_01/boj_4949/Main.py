import sys

input = sys.stdin.readline

while True:
    s = input().rstrip()
    if s == ".":
        break

    stack = []
    flag = True

    for c in s:
        if c == "(" or c == "[":
            stack.append(c)
        elif c == ")" or c == "]":
            if stack and (stack[-1] == "(" and c == ")" or stack[-1] == "[" and c == "]"):
                stack.pop()
            else:
                flag = False
                break

    if stack:
        flag = False

    print("yes" if flag else "no")
