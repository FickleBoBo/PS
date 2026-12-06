import sys
from collections import deque

input = sys.stdin.readline


def bfs(sr, sc, fire):
    q = deque([(sr, sc)])

    vis = [[False] * w for _ in range(h)]
    vis[sr][sc] = True

    dist = 0

    while q:
        for _ in range(len(fire)):
            r, c = fire.popleft()

            for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < h and 0 <= nc < w):
                    continue
                if grid[nr][nc] in "#*":
                    continue

                fire.append((nr, nc))
                grid[nr][nc] = "*"

        for _ in range(len(q)):
            r, c = q.popleft()

            if r in (0, h - 1) or c in (0, w - 1):
                return dist + 1

            for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < h and 0 <= nc < w):
                    continue
                if grid[nr][nc] != "." or vis[nr][nc]:
                    continue

                q.append((nr, nc))
                vis[nr][nc] = True

        dist += 1

    return -1


t = int(input())
for _ in range(t):
    w, h = map(int, input().split())
    grid = [list(input().rstrip()) for _ in range(h)]

    fire = deque()
    for i in range(h):
        for j in range(w):
            if grid[i][j] == "@":
                sr, sc = i, j
            elif grid[i][j] == "*":
                fire.append((i, j))

    dist = bfs(sr, sc, fire)
    if dist != -1:
        print(dist)
    else:
        print("IMPOSSIBLE")
