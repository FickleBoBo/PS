import sys

input = sys.stdin.readline

n = int(input())

res = 1000 - n
print(res // 500 + res % 500 // 100 + res % 100 // 50 + res % 50 // 10 + res % 10 // 5 + res % 5)
