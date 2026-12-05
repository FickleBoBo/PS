import sys

input = sys.stdin.readline


def dfs(n, r, c):
    if n == 0:
        return 0

    length = 1 << (n - 1)
    area = length * length

    if r < length:
        if c < length:
            return dfs(n - 1, r, c)
        else:
            return area + dfs(n - 1, r, c - length)
    else:
        if c < length:
            return area * 2 + dfs(n - 1, r - length, c)
        else:
            return area * 3 + dfs(n - 1, r - length, c - length)


n, r, c = map(int, input().split())
print(dfs(n, r, c))
