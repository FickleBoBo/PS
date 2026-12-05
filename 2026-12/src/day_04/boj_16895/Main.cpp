#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    vector<int> piles(n);
    for (int& x : piles) cin >> x;

    int nimSum = 0;
    for (int x : piles) nimSum ^= x;

    int cnt = 0;
    for (int x : piles) {
        if (x > (x ^ nimSum)) cnt++;
    }

    cout << cnt;
}
