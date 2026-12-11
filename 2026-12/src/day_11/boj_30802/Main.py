import sys

input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))
t, p = map(int, input().split())

print(sum((x + t - 1) // t for x in arr))
print(n // p, n % p)
