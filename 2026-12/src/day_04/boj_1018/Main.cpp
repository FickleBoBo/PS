#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m;
    cin >> n >> m;

    vector<string> grid(n);
    for (string& x : grid) cin >> x;

    int mn = 32;
    for (int r = 0; r <= n - 8; r++) {
        for (int c = 0; c <= m - 8; c++) {
            int cnt1 = 0;
            int cnt2 = 0;

            for (int i = r; i < r + 8; i++) {
                for (int j = c; j < c + 8; j++) {
                    if ((i + j) % 2 == 0) {
                        if (grid[i][j] == 'B') {
                            cnt1++;
                        } else {
                            cnt2++;
                        }
                    } else {
                        if (grid[i][j] == 'W') {
                            cnt1++;
                        } else {
                            cnt2++;
                        }
                    }
                }
            }

            mn = min(mn, min(cnt1, cnt2));
        }
    }

    cout << mn;
}
