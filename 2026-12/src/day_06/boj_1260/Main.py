import sys
from collections import deque

input = sys.stdin.readline

sys.setrecursionlimit(10**6)


def dfs(cur):
    vis[cur] = True
    print(cur, end=" ")

    for nxt in adj[cur]:
        if vis[nxt]:
            continue
        dfs(nxt)


def bfs(start):
    q = deque([start])
    vis[start] = True

    while q:
        cur = q.popleft()
        print(cur, end=" ")

        for nxt in adj[cur]:
            if vis[nxt]:
                continue

            q.append(nxt)
            vis[nxt] = True


n, m, k = map(int, input().split())
adj = [[] for _ in range(1 + n)]
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

for x in adj:
    x.sort()

vis = [False] * (1 + n)
dfs(k)

print()

vis = [False] * (1 + n)
bfs(k)
