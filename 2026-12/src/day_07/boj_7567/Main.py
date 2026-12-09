import sys

input = sys.stdin.readline

s = input().rstrip()
print(10 + sum(5 if a == b else 10 for a, b in zip(s, s[1:])))
