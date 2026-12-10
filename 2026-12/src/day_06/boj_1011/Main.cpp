#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        int x, y;
        cin >> x >> y;

        int n = sqrt(y - x);
        if (y - x == n * n) {
            cout << 2 * n - 1 << '\n';
        } else if (y - x > n * (n + 1)) {
            cout << 2 * n + 1 << '\n';
        } else {
            cout << 2 * n << '\n';
        }
    }
}
