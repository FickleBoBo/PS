import sys

input = sys.stdin.readline

s = "".join(c for c in input().rstrip() if not c.isdigit())
k = input().rstrip()

print(int(k in s))
