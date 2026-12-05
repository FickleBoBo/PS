import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())

    arr = []
    for _ in range(n):
        name, amount = input().split()
        arr.append((int(amount), name))
    print(max(arr)[1])
