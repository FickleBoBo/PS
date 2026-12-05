#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    int nimSum = 0;
    bool flag = false;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        nimSum ^= x;
        if (x > 1) flag = true;
    }

    if (flag) {
        cout << (nimSum ? "koosaga" : "cubelover");
    } else {
        cout << (n % 2 == 0 ? "koosaga" : "cubelover");
    }
}
