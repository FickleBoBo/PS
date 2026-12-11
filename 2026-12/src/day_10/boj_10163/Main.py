import sys

input = sys.stdin.readline

grid = [[0] * 1001 for _ in range(1001)]

n = int(input())
for i in range(1, n + 1):
    sr, sc, rlen, clen = map(int, input().split())
    for r in range(sr, sr + rlen):
        grid[r][sc : sc + clen] = [i] * clen

cnt = [0] * (1 + n)
for row in grid:
    for x in row:
        cnt[x] += 1

for i in range(1, n + 1):
    print(cnt[i])
