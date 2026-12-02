import sys

input = sys.stdin.readline


def mod_pow(a, b, c):
    res = 1
    while b > 0:
        if b & 1:
            res = res * a % c
        a = a * a % c
        b >>= 1
    return res


a, b, c = map(int, input().split())
print(mod_pow(a, b, c))
