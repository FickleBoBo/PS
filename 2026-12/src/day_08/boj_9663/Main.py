import sys

input = sys.stdin.readline


def dfs(depth):
    if depth == n:
        return 1
    cnt = 0

    for i in range(n):
        if vis[i] or diag1[depth + i] or diag2[depth - i + n]:
            continue

        vis[i] = diag1[depth + i] = diag2[depth - i + n] = True
        cnt += dfs(depth + 1)
        vis[i] = diag1[depth + i] = diag2[depth - i + n] = False

    return cnt


n = int(input())
vis = [False] * n
diag1 = [False] * (n * 2)
diag2 = [False] * (n * 2)

print(dfs(0))
