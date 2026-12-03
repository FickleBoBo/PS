#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        int h, w, n;
        cin >> h >> w >> n;
        n--;

        if (n / h + 1 >= 10) {
            cout << n % h + 1 << n / h + 1 << '\n';
        } else {
            cout << n % h + 1 << 0 << n / h + 1 << '\n';
        }
    }
}
