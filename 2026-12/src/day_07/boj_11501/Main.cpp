#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        int n;
        cin >> n;

        vector<int> v(n);
        for (int& x : v) cin >> x;

        long long ans = 0;
        int mx = 0;
        for (int i = n - 1; i >= 0; i--) {
            mx = max(mx, v[i]);
            ans += mx - v[i];
        }

        cout << ans << '\n';
    }
}
