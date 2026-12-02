import sys

input = sys.stdin.readline

stack = []
cnt = 0

s = input().rstrip()
prv = ""

for c in s:
    if c == "(":
        stack.append(c)
    else:
        if prv == "(":
            stack.pop()
            cnt += len(stack)
        else:
            stack.pop()
            cnt += 1

    prv = c

print(cnt)
