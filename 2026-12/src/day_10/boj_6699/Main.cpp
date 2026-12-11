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

    while (true) {
        int k;
        cin >> k;

        if (k == 0) break;

        vector<int> v(k);
        for (int& x : v) cin >> x;

        vector<int> grundy(1 + 10000);
        for (int i = 1; i <= 10000; i++) {
            vector<int> nxt;

            for (int x : v) {
                if (i >= x) nxt.push_back(grundy[i - x]);
            }

            grundy[i] = mex(nxt);
        }

        int m;
        cin >> m;

        while (m--) {
            int n;
            cin >> n;

            int nimSum = 0;
            while (n--) {
                int x;
                cin >> x;
                nimSum ^= grundy[x];
            }

            cout << (nimSum ? "W" : "L");
        }
        cout << '\n';
    }
}
