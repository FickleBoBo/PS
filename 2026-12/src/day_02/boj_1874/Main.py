import sys

input = sys.stdin.readline
out = []

stack = []
cur = 1

n = int(input())
for _ in range(n):
    x = int(input())

    while cur <= x:
        stack.append(cur)
        cur += 1
        out.append("+")

    if stack[-1] != x:
        print("NO")
        sys.exit()

    stack.pop()
    out.append("-")

print("\n".join(out))
