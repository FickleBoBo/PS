import sys

input = sys.stdin.readline

n = int(input())

div = 2
while n > 1:
    while n % div == 0:
        n //= div
        print(div)
    div += 1
