import sys
from collections import deque

input = sys.stdin.readline


def bfs(sr, sc):
    q = deque([(sr, sc)])
    grid[sr][sc] = 0
    cnt = 1

    while q:
        r, c = q.popleft()

        for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < m):
                continue
            if grid[nr][nc] == 0:
                continue

            q.append((nr, nc))
            grid[nr][nc] = 0
            cnt += 1

    return cnt


n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

cnt = 0
mx = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] == 1:
            cnt += 1
            mx = max(mx, bfs(i, j))

print(cnt)
print(mx)
