#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    vector<int> v(5);
    for (int& x : v) cin >> x;

    int ans = 1;
    while (true) {
        int cnt = 0;
        for (int x : v) {
            if (ans % x == 0) cnt++;
        }

        if (cnt >= 3) break;
        ans++;
    }

    cout << ans;
}
