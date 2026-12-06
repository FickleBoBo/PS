import sys

input = sys.stdin.readline

sys.setrecursionlimit(10**6)


def dfs(r, c):
    grid[r][c] = True
    cnt = 1

    for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        nr, nc = r + dr, c + dc

        if not (0 <= nr < n and 0 <= nc < m):
            continue
        if grid[nr][nc]:
            continue

        cnt += dfs(nr, nc)

    return cnt


m, n, k = map(int, input().split())
grid = [[False] * m for _ in range(n)]

for _ in range(k):
    sr, sc, er, ec = map(int, input().split())

    for r in range(sr, er):
        for c in range(sc, ec):
            grid[r][c] = True

arr = []
for i in range(n):
    for j in range(m):
        if not grid[i][j]:
            arr.append(dfs(i, j))
arr.sort()

print(len(arr))
print(*arr)
