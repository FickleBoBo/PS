import sys

input = sys.stdin.readline

n, m = map(int, input().split())

pos = []
for i in range(n):
    row = map(int, input().split())
    for j, x in enumerate(row):
        if x == 1:
            pos.append((i, j))

print(abs(pos[0][0] - pos[1][0]) + abs(pos[0][1] - pos[1][1]))
