#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    int nimSum = 0;
    while (n--) {
        int x;
        cin >> x;

        if (x % 2) {
            nimSum ^= (x + 1) / 2;
        } else {
            nimSum ^= x / 2 - 1;
        }
    }

    cout << (nimSum ? "koosaga" : "cubelover");
}
