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

    int n;
    cin >> n;

    vector<int> grundy(1 + n);
    for (int i = 3; i <= n; i++) {
        vector<int> nxt;

        for (int k = 2; k * (k + 1) / 2 <= i; k++) {
            int r = i - k * (k - 1) / 2;
            if (r % k != 0) continue;
            int a = r / k;

            int x = 0;
            for (int t = a; t < a + k; t++) {
                x ^= grundy[t];
            }

            nxt.push_back(x);
        }

        grundy[i] = mex(nxt);
    }

    if (grundy[n] > 0) {
        for (int k = 2; k * (k + 1) / 2 <= n; k++) {
            int r = n - k * (k - 1) / 2;
            if (r % k != 0) continue;
            int a = r / k;

            int x = 0;
            for (int t = a; t < a + k; t++) {
                x ^= grundy[t];
            }

            if (x == 0) {
                cout << k;
                return 0;
            }
        }
    } else {
        cout << -1;
    }
}
