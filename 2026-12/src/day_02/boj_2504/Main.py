import sys

input = sys.stdin.readline

stack = []
total = 0
mul = 1

s = input().rstrip()
prv = ""

for c in s:
    if c == "(":
        mul *= 2
        stack.append(c)
    elif c == "[":
        mul *= 3
        stack.append(c)
    elif c == ")":
        if not stack or stack[-1] != "(":
            print(0)
            sys.exit()

        if prv == "(":
            total += mul
        mul //= 2
        stack.pop()
    else:
        if not stack or stack[-1] != "[":
            print(0)
            sys.exit()

        if prv == "[":
            total += mul
        mul //= 3
        stack.pop()

    prv = c

if not stack:
    print(total)
else:
    print(0)
