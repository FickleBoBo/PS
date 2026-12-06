import sys
from collections import deque

input = sys.stdin.readline


def bfs(sr, sc):
    q = deque([(sr, sc)])
    grid[sr][sc] = True
    cnt = 1

    while q:
        r, c = q.popleft()

        for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < m):
                continue
            if grid[nr][nc]:
                continue

            q.append((nr, nc))
            grid[nr][nc] = True
            cnt += 1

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
            arr.append(bfs(i, j))
arr.sort()

print(len(arr))
print(*arr)
