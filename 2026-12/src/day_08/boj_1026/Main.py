import sys

input = sys.stdin.readline

input()
a = sorted(map(int, input().split()))
b = sorted(map(int, input().split()), reverse=True)

print(sum(x * y for x, y in zip(a, b)))
