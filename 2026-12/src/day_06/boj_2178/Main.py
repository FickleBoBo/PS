import sys
from collections import deque

input = sys.stdin.readline


def bfs():
    q = deque([(0, 0)])

    vis = [[False] * m for _ in range(n)]
    vis[0][0] = True

    dist = 1

    while q:
        for _ in range(len(q)):
            r, c = q.popleft()

            if (r, c) == (n - 1, m - 1):
                return dist

            for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < n and 0 <= nc < m):
                    continue
                if grid[nr][nc] == "0" or vis[nr][nc]:
                    continue

                q.append((nr, nc))
                vis[nr][nc] = True

        dist += 1


n, m = map(int, input().split())
grid = [input().rstrip() for _ in range(n)]

print(bfs())
