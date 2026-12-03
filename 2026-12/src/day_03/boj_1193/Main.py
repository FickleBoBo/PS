import sys

input = sys.stdin.readline

x = int(input())

diag = 1
while x > diag:
    x -= diag
    diag += 1

if diag % 2 == 0:
    p, q = x, diag + 1 - x
else:
    p, q = diag + 1 - x, x

print(f"{p}/{q}")
