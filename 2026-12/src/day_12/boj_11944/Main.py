import sys

input = sys.stdin.readline

n, m = map(int, input().split())

res = str(n) * n
print(res[:m])
