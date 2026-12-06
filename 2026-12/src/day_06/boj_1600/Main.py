import sys
from collections import deque

input = sys.stdin.readline


def bfs():
    q = deque([(0, 0, 0)])

    vis = [[[False] * (1 + k) for _ in range(w)] for _ in range(h)]
    vis[0][0][0] = True

    dist = 0

    while q:
        for _ in range(len(q)):
            r, c, used = q.popleft()

            if (r, c) == (h - 1, w - 1):
                return dist

            for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < h and 0 <= nc < w):
                    continue
                if grid[nr][nc] == 1 or vis[nr][nc][used]:
                    continue

                q.append((nr, nc, used))
                vis[nr][nc][used] = True

            if used == k:
                continue

            for dr, dc in ((-1, -2), (-2, -1), (-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < h and 0 <= nc < w):
                    continue
                if grid[nr][nc] == 1 or vis[nr][nc][used + 1]:
                    continue

                q.append((nr, nc, used + 1))
                vis[nr][nc][used + 1] = True

        dist += 1

    return -1


k = int(input())
w, h = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(h)]

print(bfs())
