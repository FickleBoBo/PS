import sys

input = sys.stdin.readline

n, w, h = map(int, input().split())
for _ in range(n):
    x = int(input())

    if x * x <= w * w + h * h:
        print("DA")
    else:
        print("NE")
