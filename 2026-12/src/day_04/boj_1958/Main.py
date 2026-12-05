import sys

input = sys.stdin.readline

s1 = input().rstrip()
s2 = input().rstrip()
s3 = input().rstrip()
l, m, n = len(s1), len(s2), len(s3)

dp = [[[0] * (1 + n) for _ in range(1 + m)] for _ in range(1 + l)]
for i in range(1, l + 1):
    for j in range(1, m + 1):
        for k in range(1, n + 1):
            if s1[i - 1] == s2[j - 1] == s3[k - 1]:
                dp[i][j][k] = dp[i - 1][j - 1][k - 1] + 1
            else:
                dp[i][j][k] = max(dp[i - 1][j][k], dp[i][j - 1][k], dp[i][j][k - 1])

print(dp[l][m][n])
