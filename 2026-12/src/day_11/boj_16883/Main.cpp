#include <bits/stdc++.h>
using namespace std;

const int MAX_N = 1 + 20 + 1;
char grid[2][MAX_N][MAX_N];
int grundy[2][MAX_N][MAX_N][MAX_N][MAX_N];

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

    int n, m;
    cin >> n >> m;

    vector<string> tmp(n);
    for (string& s : tmp) cin >> s;

    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            grid[(r + c) % 2][(r + c) / 2 + 1][(r - c + m - 1) / 2 + 1] = tmp[r][c];
        }
    }

    int len = (n + m) / 2;
    for (int color = 0; color < 2; color++) {
        for (int da = 1; da <= len; da++) {
            for (int db = 1; db <= len; db++) {
                for (int sa = 1; sa + da - 1 <= len; sa++) {
                    for (int sb = 1; sb + db - 1 <= len; sb++) {
                        int ea = sa + da - 1;
                        int eb = sb + db - 1;

                        vector<int> nxt;

                        for (int a = sa; a <= ea; a++) {
                            for (int b = sb; b <= eb; b++) {
                                char op = grid[color][a][b];
                                if (op == '\0') continue;

                                auto& g = grundy[color];
                                if (op == 'L') {
                                    nxt.push_back(g[sa][sb][a - 1][eb] ^ g[a + 1][sb][ea][eb]);
                                } else if (op == 'R') {
                                    nxt.push_back(g[sa][sb][ea][b - 1] ^ g[sa][b + 1][ea][eb]);
                                } else {
                                    nxt.push_back(g[sa][sb][a - 1][b - 1] ^ g[sa][b + 1][a - 1][eb] ^
                                                  g[a + 1][sb][ea][b - 1] ^ g[a + 1][b + 1][ea][eb]);
                                }
                            }
                        }

                        grundy[color][sa][sb][ea][eb] = mex(nxt);
                    }
                }
            }
        }
    }

    cout << (grundy[0][1][1][len][len] ^ grundy[1][1][1][len][len] ? "koosaga" : "cubelover");
}
