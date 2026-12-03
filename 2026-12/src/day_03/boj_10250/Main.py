import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    h, w, n = map(int, input().split())
    n -= 1

    if n // h + 1 >= 10:
        print(f"{n % h + 1}{n // h + 1}")
    else:
        print(f"{n % h + 1}0{n // h + 1}")
