import sys

input = sys.stdin.readline

input()
arr = sorted(map(int, input().split()), reverse=True)

print(sum(x * i for i, x in enumerate(arr, 1)))
