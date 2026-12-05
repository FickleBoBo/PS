import sys

input = sys.stdin.readline

n, m = map(int, input().split())
grid = [input().rstrip() for _ in range(n)]

mn = 32
for r in range(n - 8 + 1):
    for c in range(m - 8 + 1):
        cnt1, cnt2 = 0, 0

        for i in range(r, r + 8):
            for j in range(c, c + 8):
                if (i + j) % 2 == 0:
                    if grid[i][j] == "B":
                        cnt1 += 1
                    else:
                        cnt2 += 1
                else:
                    if grid[i][j] == "W":
                        cnt1 += 1
                    else:
                        cnt2 += 1

        mn = min(mn, cnt1, cnt2)

print(mn)
