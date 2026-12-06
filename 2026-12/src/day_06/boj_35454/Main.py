import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    if n % 3 == 0:
        print(2 ** (n // 3))
    else:
        print(0)
