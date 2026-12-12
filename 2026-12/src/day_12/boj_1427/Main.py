import sys

input = sys.stdin.readline

s = input().rstrip()
print("".join(sorted(s, reverse=True)))
