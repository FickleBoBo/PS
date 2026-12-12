import sys

input = sys.stdin.readline

n = int(input())

x = 666
while True:
    if "666" in str(x):
        n -= 1
        if n == 0:
            break
    x += 1

print(x)
