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
    for (int i = 2; i <= n; i++) {
        vector<int> nxt;

        for (int j = 0; j <= (i - 2) / 2; j++) {
            nxt.push_back(grundy[j] ^ grundy[i - 2 - j]);
        }

        grundy[i] = mex(nxt);
    }

    cout << (grundy[n] ? 1 : 2);
}
