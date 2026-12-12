import sys

input = sys.stdin.readline

arr = [int(input()) for _ in range(10)]

total = 0
for x in arr:
    if total + x > 100 and 100 - total < total + x - 100:
        break
    total += x

print(total)
