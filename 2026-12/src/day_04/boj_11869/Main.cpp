#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int m;
    cin >> m;

    int nimSum = 0;
    while (m--) {
        int x;
        cin >> x;
        nimSum ^= x;
    }

    cout << (nimSum ? "koosaga" : "cubelover");
}
