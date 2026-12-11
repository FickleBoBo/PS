import sys

input = sys.stdin.readline

l, p = map(int, input().split())
arr = list(map(int, input().split()))

print(*(x - l * p for x in arr))
