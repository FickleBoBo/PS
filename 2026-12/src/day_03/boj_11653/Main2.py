import sys

input = sys.stdin.readline

n = int(input())

div = 2
while div * div <= n:
    while n % div == 0:
        n //= div
        print(div)
    div += 1

if n > 1:
    print(n)
