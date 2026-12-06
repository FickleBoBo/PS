import sys
from collections import deque

input = sys.stdin.readline


def bfs():
    q = deque([1])

    vis = [False] * (1 + n)
    vis[1] = True

    cnt = 0

    while q:
        cur = q.popleft()

        for nxt in range(1, 1 + n):
            if not adj[cur][nxt] or vis[nxt]:
                continue

            q.append(nxt)
            vis[nxt] = True
            cnt += 1

    return cnt


n = int(input())
m = int(input())
adj = [[False] * (1 + n) for _ in range(1 + n)]
for _ in range(m):
    u, v = map(int, input().split())
    adj[u][v] = adj[v][u] = True

print(bfs())
