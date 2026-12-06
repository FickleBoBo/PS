import sys
from collections import deque

input = sys.stdin.readline


def bfs(sr, sc):
    q = deque([(sr, sc)])
    grid[sr][sc] = False

    while q:
        r, c = q.popleft()

        for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < m):
                continue
            if not grid[nr][nc]:
                continue

            q.append((nr, nc))
            grid[nr][nc] = False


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
                bfs(i, j)
                cnt += 1

    print(cnt)
