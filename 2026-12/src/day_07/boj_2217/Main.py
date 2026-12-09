import sys

input = sys.stdin.readline

n = int(input())
arr = sorted(int(input()) for _ in range(n))

print(max(x * (n - i) for i, x in enumerate(arr)))
