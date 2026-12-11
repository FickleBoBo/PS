import sys

input = sys.stdin.readline

n = int(input())
ans = 1 + sum(int(input()) - 1 for _ in range(n))

print(ans)
