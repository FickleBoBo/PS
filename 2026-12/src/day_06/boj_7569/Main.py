import sys
from collections import deque

input = sys.stdin.readline

m, n, h = map(int, input().split())
grid = [[list(map(int, input().split())) for _ in range(n)] for _ in range(h)]

q = deque()
dist = [[[-1] * m for _ in range(n)] for _ in range(h)]

for i in range(h):
    for j in range(n):
        for k in range(m):
            if grid[i][j][k] == 1:
                q.append((i, j, k))
                dist[i][j][k] = 0

while q:
    z, r, c = q.popleft()

    for dz, dr, dc in ((0, -1, 0), (0, 0, 1), (0, 1, 0), (0, 0, -1), (-1, 0, 0), (1, 0, 0)):
        nz, nr, nc = z + dz, r + dr, c + dc

        if not (0 <= nz < h and 0 <= nr < n and 0 <= nc < m):
            continue
        if grid[nz][nr][nc] != 0 or dist[nz][nr][nc] != -1:
            continue

        q.append((nz, nr, nc))
        dist[nz][nr][nc] = dist[z][r][c] + 1

if any(grid[i][j][k] == 0 and dist[i][j][k] == -1 for i in range(h) for j in range(n) for k in range(m)):
    print(-1)
else:
    print(max(max(map(max, box)) for box in dist))
