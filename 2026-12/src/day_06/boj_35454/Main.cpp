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

        if (n % 3 == 0) {
            cout << (1LL << (n / 3)) << '\n';
        } else {
            cout << 0 << '\n';
        }
    }
}
