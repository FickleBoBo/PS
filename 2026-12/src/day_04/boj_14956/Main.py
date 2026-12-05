import sys

input = sys.stdin.readline


def dfs(n, m):
    if n == 1:
        return 1, 1

    length = n // 2
    area = length * length

    q = (m - 1) // area
    nxt = (m - 1) % area + 1

    x, y = dfs(length, nxt)

    if q == 0:
        return y, x
    if q == 1:
        return x, y + length
    if q == 2:
        return x + length, y + length
    return 2 * length - y + 1, length - x + 1


n, m = map(int, input().split())
print(*dfs(n, m))
