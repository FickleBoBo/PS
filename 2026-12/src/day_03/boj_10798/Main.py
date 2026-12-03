import sys

input = sys.stdin.readline

grid = [input().rstrip() for _ in range(5)]

for j in range(15):
    for i in range(5):
        if j < len(grid[i]):
            print(grid[i][j], end="")
