import sys
from collections import deque

input = sys.stdin.readline


def bfs():
    q = deque([s])

    vis = [False] * (1 + f)
    vis[s] = True

    dist = 0

    while q:
        for _ in range(len(q)):
            cur = q.popleft()

            if cur == g:
                return dist

            up = cur + u
            if up <= f and not vis[up]:
                q.append(up)
                vis[up] = True

            down = cur - d
            if down >= 1 and not vis[down]:
                q.append(down)
                vis[down] = True

        dist += 1

    return -1


f, s, g, u, d = map(int, input().split())

dist = bfs()
if dist != -1:
    print(dist)
else:
    print("use the stairs")
