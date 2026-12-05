import sys

input = sys.stdin.readline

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

print(n + m - dp[n][m])
