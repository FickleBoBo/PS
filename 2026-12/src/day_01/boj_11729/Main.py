import sys

input = sys.stdin.readline
out = []


def dfs(n, start, by, end):
    if n == 0:
        return

    dfs(n - 1, start, end, by)

    out.append(f"{start} {end}")

    dfs(n - 1, by, start, end)


n = int(input())
dfs(n, 1, 2, 3)

print(len(out))
print("\n".join(out))
