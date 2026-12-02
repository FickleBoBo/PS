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
        cnt[grid[sr][sc] + 1] += 1
    else:
        mr1 = sr + (er - sr) // 3
        mc1 = sc + (ec - sc) // 3
        mr2 = sr + (er - sr) // 3 * 2
        mc2 = sc + (ec - sc) // 3 * 2

        dfs(sr, sc, mr1, mc1)
        dfs(sr, mc1, mr1, mc2)
        dfs(sr, mc2, mr1, ec)
        dfs(mr1, sc, mr2, mc1)
        dfs(mr1, mc1, mr2, mc2)
        dfs(mr1, mc2, mr2, ec)
        dfs(mr2, sc, er, mc1)
        dfs(mr2, mc1, er, mc2)
        dfs(mr2, mc2, er, ec)


n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
cnt = [0] * 3

dfs(0, 0, n, n)

print(cnt[0])
print(cnt[1])
print(cnt[2])
