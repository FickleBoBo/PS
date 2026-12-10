#include <bits/stdc++.h>
using namespace std;

int grid[1000][1000];

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m;
    cin >> n >> m;

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> grid[i][j];
        }
    }

    int nimSum = 0;
    for (int i = 0; i < n; i++) {
        int grundy = 0;
        for (int j = m - 1; j >= 0; j--) {
            if (grid[i][j] <= grundy) {
                grundy = grid[i][j] - 1;
            } else {
                grundy = grid[i][j];
            }
        }
        nimSum ^= grundy;
    }

    cout << (nimSum ? "koosaga" : "cubelover");
}
