import sys

input = sys.stdin.readline

vis = [[False] * 100 for _ in range(100)]

n = int(input())
for _ in range(n):
    sr, sc = map(int, input().split())
    for r in range(sr, sr + 10):
        for c in range(sc, sc + 10):
            vis[r][c] = True

print(sum(map(sum, vis)))
