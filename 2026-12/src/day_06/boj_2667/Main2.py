import sys

input = sys.stdin.readline


def dfs(r, c):
    grid[r][c] = "0"
    cnt = 1

    for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        nr, nc = r + dr, c + dc

        if not (0 <= nr < n and 0 <= nc < n):
            continue
        if grid[nr][nc] == "0":
            continue

        cnt += dfs(nr, nc)

    return cnt


n = int(input())
grid = [list(input().rstrip()) for _ in range(n)]

arr = []
for i in range(n):
    for j in range(n):
        if grid[i][j] == "1":
            arr.append(dfs(i, j))
arr.sort()

print(len(arr))
print(*arr, sep="\n")
