import sys

input = sys.stdin.readline

input()
s = input().rstrip()

res = "".join(c for c in s if c not in "JAV")
print(res if res else "nojava")
