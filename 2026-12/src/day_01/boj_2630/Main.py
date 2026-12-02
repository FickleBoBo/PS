import sys

input = sys.stdin.readline


def check(sr, sc, er, ec):
    for r in range(sr, er):
        for c in range(sc, ec):
            if grid[r][c] != grid[sr][sc]:
                return False
    return True


def dfs(sr, sc, er, ec):
    if check(sr, sc, er, ec):
        cnt[grid[sr][sc]] += 1
    else:
        mr = (sr + er) // 2
        mc = (sc + ec) // 2

        dfs(sr, sc, mr, mc)
        dfs(sr, mc, mr, ec)
        dfs(mr, sc, er, mc)
        dfs(mr, mc, er, ec)


n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
cnt = [0] * 2

dfs(0, 0, n, n)

print(cnt[0])
print(cnt[1])
