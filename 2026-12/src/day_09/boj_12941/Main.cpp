#include <bits/stdc++.h>
using namespace std;

int grundy(int x, bool kIsOdd) {
    if (!kIsOdd) {
        if (x <= 2) return x;
        return x % 2 == 0 ? 1 : 0;
    }

    if (x % 2 != 0) return x <= 3 ? 1 : 0;

    int a = x <= 4 ? 1 : 0;
    int b = grundy(x / 2, true);

    int g = 0;
    while (g == a || g == b) g++;
    return g;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, k;
    cin >> n >> k;

    int nimSum = 0;
    while (n--) {
        int x;
        cin >> x;
        nimSum ^= grundy(x, k % 2 != 0);
    }

    cout << (nimSum ? "Kevin" : "Nicky");
}
