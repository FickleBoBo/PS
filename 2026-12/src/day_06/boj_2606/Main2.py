import sys

input = sys.stdin.readline


def dfs(cur):
    vis[cur] = True
    cnt = 1

    for nxt in range(1, 1 + n):
        if not adj[cur][nxt] or vis[nxt]:
            continue
        cnt += dfs(nxt)

    return cnt


n = int(input())
m = int(input())
adj = [[False] * (1 + n) for _ in range(1 + n)]
for _ in range(m):
    u, v = map(int, input().split())
    adj[u][v] = adj[v][u] = True

vis = [False] * (1 + n)
print(dfs(1) - 1)
