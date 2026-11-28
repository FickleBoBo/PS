import sys

input = sys.stdin.readline

a, b, c = map(int, input().split())

mx = max(a, b, c)
left = a + b + c - mx

if mx < left:
    print(a + b + c)
else:
    print(2 * left - 1)
