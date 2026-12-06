import sys

input = sys.stdin.readline

sys.setrecursionlimit(10**6)


def dfs(r, c):
    grid[r][c] = False

    for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        nr, nc = r + dr, c + dc

        if not (0 <= nr < n and 0 <= nc < m):
            continue
        if not grid[nr][nc]:
            continue

        dfs(nr, nc)


t = int(input())
for _ in range(t):
    m, n, k = map(int, input().split())
    grid = [[False] * m for _ in range(n)]
    for _ in range(k):
        c, r = map(int, input().split())
        grid[r][c] = True

    cnt = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j]:
                dfs(i, j)
                cnt += 1

    print(cnt)
