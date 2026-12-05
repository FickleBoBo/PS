import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    s = input().rstrip()

    total = 0
    for token in s.split("X"):
        length = len(token)
        total += length * (length + 1) // 2

    print(total)
