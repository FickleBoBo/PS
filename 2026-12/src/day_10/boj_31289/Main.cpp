#include <bits/stdc++.h>
using namespace std;

const int MAX = 200;
int dp[1 + MAX][1 + MAX][1 + MAX];

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    for (int i = 0; i <= MAX; i++) {
        for (int j = 0; j <= MAX; j++) {
            for (int k = 0; k <= MAX; k++) {
                int sum = i + j + k;
                int mn = sum;
                if (i ^ j ^ k) {
                    if (i > (j ^ k)) mn = min(mn, dp[j ^ k][j][k]);
                    if (j > (i ^ k)) mn = min(mn, dp[i][i ^ k][k]);
                    if (k > (i ^ j)) mn = min(mn, dp[i][j][i ^ j]);
                } else {
                    for (int x = 0; x < i; x++) mn = min(mn, dp[x][j][k]);
                    for (int y = 0; y < j; y++) mn = min(mn, dp[i][y][k]);
                    for (int z = 0; z < k; z++) mn = min(mn, dp[i][j][z]);
                }
                dp[i][j][k] = sum - mn;
            }
        }
    }

    int t;
    cin >> t;

    while (t--) {
        int x, y, z;
        cin >> x >> y >> z;
        cout << dp[x][y][z] * 10000 << ' ' << (x + y + z - dp[x][y][z]) * 10000 << '\n';
    }
}
