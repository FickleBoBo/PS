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

        vector<int> piles(1 + n);
        for (int i = 1; i <= n; i++) cin >> piles[i];

        int nimSum = 0;
        for (int i = n; i >= 1; i -= 2) nimSum ^= (piles[i] - piles[i - 1]);
        cout << (nimSum ? "TAK\n" : "NIE\n");
    }
}
