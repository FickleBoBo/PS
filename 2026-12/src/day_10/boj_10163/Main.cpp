#include <bits/stdc++.h>
using namespace std;

const int MAX = 1001;
int grid[MAX][MAX];
int cnt[1 + 100];

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    for (int i = 1; i <= n; i++) {
        int sr, sc, rlen, clen;
        cin >> sr >> sc >> rlen >> clen;

        for (int r = sr; r < sr + rlen; r++) {
            for (int c = sc; c < sc + clen; c++) {
                grid[r][c] = i;
            }
        }
    }

    for (int r = 0; r < MAX; r++) {
        for (int c = 0; c < MAX; c++) {
            cnt[grid[r][c]]++;
        }
    }

    for (int i = 1; i <= n; i++) {
        cout << cnt[i] << '\n';
    }
}
