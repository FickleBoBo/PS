import sys

input = sys.stdin.readline

k = int(input())
d1, d2 = map(int, input().split())
print(k * k - (d1 - d2) ** 2 / 4)
