import sys
from collections import deque

input = sys.stdin.readline


def bfs(sr, sc, er, ec):
    q = deque([(sr, sc)])

    vis = [[False] * n for _ in range(n)]
    vis[sr][sc] = True

    dist = 0

    while q:
        for _ in range(len(q)):
            r, c = q.popleft()

            if (r, c) == (er, ec):
                return dist

            for dr, dc in ((-1, -2), (-2, -1), (-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < n and 0 <= nc < n):
                    continue
                if vis[nr][nc]:
                    continue

                q.append((nr, nc))
                vis[nr][nc] = True

        dist += 1


t = int(input())
for _ in range(t):
    n = int(input())
    sr, sc = map(int, input().split())
    er, ec = map(int, input().split())

    print(bfs(sr, sc, er, ec))
