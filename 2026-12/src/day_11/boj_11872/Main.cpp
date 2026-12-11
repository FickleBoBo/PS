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

        if (x % 4 == 0) {
            nimSum ^= x - 1;
        } else if (x % 4 == 3) {
            nimSum ^= x + 1;
        } else {
            nimSum ^= x;
        }
    }

    cout << (nimSum ? "koosaga" : "cubelover");
}
