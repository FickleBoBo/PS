#include <bits/stdc++.h>
using namespace std;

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

    vector<int> grundy(1 + 10000);
    for (int i = 2; i <= 10000; i++) {
        vector<int> nxt;

        for (int j = 2; j <= i; j++) {
            if (i % j == 0) nxt.push_back(grundy[i / j]);
        }

        grundy[i] = mex(nxt);
    }

    int t;
    cin >> t;

    for (int tc = 1; tc <= t; tc++) {
        int n, m;
        cin >> n >> m;

        int nimSum = 0;
        for (int i = 0; i < n; i++) {
            int g = 0;
            for (int j = 0; j < m; j++) {
                int x;
                cin >> x;
                g += grundy[x];
            }
            nimSum ^= g;
        }

        cout << "Case #" << tc << ": " << (nimSum ? "YES\n" : "NO\n");
    }
}
