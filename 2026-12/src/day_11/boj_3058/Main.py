import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    arr = list(map(int, input().split()))
    evens = [x for x in arr if x % 2 == 0]

    print(sum(evens), min(evens))
