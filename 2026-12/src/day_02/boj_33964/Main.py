import sys

input = sys.stdin.readline

x, y = map(int, input().split())
print("1" * abs(x - y) + "2" * min(x, y))
