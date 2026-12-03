#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    long long mn, mx;
    cin >> mn >> mx;

    vector<char> chk(mx - mn + 1, true);

    for (long long i = 2; i * i <= mx; i++) {
        long long sq = i * i;
        long long q = (mn + sq - 1) / sq;

        for (long long j = sq * q; j <= mx; j += sq) {
            chk[j - mn] = false;
        }
    }

    cout << count(chk.begin(), chk.end(), true);
}
