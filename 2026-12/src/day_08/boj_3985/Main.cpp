#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int l, n;
    cin >> l >> n;

    vector<int> v(1 + l);
    int ans1 = 0;
    int mx = 0;
    for (int i = 1; i <= n; i++) {
        int s, e;
        cin >> s >> e;

        if (e - s + 1 > mx) {
            mx = e - s + 1;
            ans1 = i;
        }

        for (int j = s; j <= e; j++) {
            if (v[j] == 0) v[j] = i;
        }
    }

    vector<int> cnt(1 + n);
    for (int x : v) cnt[x]++;

    int ans2 = 0;
    mx = 0;
    for (int i = 1; i <= n; i++) {
        if (cnt[i] > mx) {
            mx = cnt[i];
            ans2 = i;
        }
    }

    cout << ans1 << '\n';
    cout << ans2 << '\n';
}
