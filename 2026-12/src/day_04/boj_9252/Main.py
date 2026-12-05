import sys

input = sys.stdin.readline


def traceback(s1, s2, dp):
    res = []

    r, c = len(s1), len(s2)
    while r > 0 and c > 0:
        if s1[r - 1] == s2[c - 1]:
            res.append(s1[r - 1])
            r -= 1
            c -= 1
        else:
            if dp[r - 1][c] > dp[r][c - 1]:
                r -= 1
            else:
                c -= 1

    return "".join(reversed(res))


s1 = input().rstrip()
s2 = input().rstrip()
n, m = len(s1), len(s2)

dp = [[0] * (1 + m) for _ in range(1 + n)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if s1[i - 1] == s2[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

print(dp[n][m])
print(traceback(s1, s2, dp))
