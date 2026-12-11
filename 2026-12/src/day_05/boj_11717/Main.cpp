#include <bits/stdc++.h>
using namespace std;

const int MAX_N = 1 + 20 + 1;
int grundy[MAX_N][MAX_N][MAX_N][MAX_N];

int mex(vector<int>& v) {
    int n = v.size();
    vector<bool> seen(1 + n);
    for (int x : v) {
        if (x <= n) seen[x] = true;
    }

    int g = 0;
    while (seen[g]) g++;
    return g;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int h, w;
    cin >> h >> w;

    vector<string> grid(h);
    for (string& s : grid) cin >> s;

    for (int dr = 1; dr <= h; dr++) {
        for (int dc = 1; dc <= w; dc++) {
            for (int sr = 1; sr + dr - 1 <= h; sr++) {
                for (int sc = 1; sc + dc - 1 <= w; sc++) {
                    int er = sr + dr - 1;
                    int ec = sc + dc - 1;

                    vector<int> nxt;

                    for (int r = sr; r <= er; r++) {
                        for (int c = sc; c <= ec; c++) {
                            if (grid[r - 1][c - 1] == 'X') continue;
                            nxt.push_back(grundy[sr][sc][r - 1][c - 1] ^ grundy[sr][c + 1][r - 1][ec] ^
                                          grundy[r + 1][sc][er][c - 1] ^ grundy[r + 1][c + 1][er][ec]);
                        }
                    }

                    grundy[sr][sc][er][ec] = mex(nxt);
                }
            }
        }
    }

    cout << (grundy[1][1][h][w] ? "First" : "Second");
}
