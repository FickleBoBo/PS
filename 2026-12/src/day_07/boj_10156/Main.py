import sys

input = sys.stdin.readline

k, n, m = map(int, input().split())
print(max(k * n - m, 0))
