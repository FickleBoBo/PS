import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    arr = sorted(map(int, input().split()))
    print(arr[7])
