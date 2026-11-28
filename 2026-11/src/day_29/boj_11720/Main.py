import sys

input = sys.stdin.readline

input()
s = input().rstrip()

print(sum(map(int, s)))
