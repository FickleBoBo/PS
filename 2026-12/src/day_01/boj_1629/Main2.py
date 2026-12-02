import sys

input = sys.stdin.readline


def mod_pow(a, b, c):
    if b == 0:
        return 1

    half = mod_pow(a, b // 2, c)
    if b % 2:
        return half * half % c * a % c
    else:
        return half * half % c


a, b, c = map(int, input().split())
print(mod_pow(a, b, c))
