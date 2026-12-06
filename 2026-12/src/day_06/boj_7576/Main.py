import sys
from collections import deque

input = sys.stdin.readline

m, n = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

q = deque()
dist = [[-1] * m for _ in range(n)]

for i in range(n):
    for j in range(m):
        if grid[i][j] == 1:
            q.append((i, j))
            dist[i][j] = 0

while q:
    r, c = q.popleft()

    for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        nr, nc = r + dr, c + dc

        if not (0 <= nr < n and 0 <= nc < m):
            continue
        if grid[nr][nc] != 0 or dist[nr][nc] != -1:
            continue

        q.append((nr, nc))
        dist[nr][nc] = dist[r][c] + 1

if any(grid[i][j] == 0 and dist[i][j] == -1 for i in range(n) for j in range(m)):
    print(-1)
else:
    print(max(map(max, dist)))
