#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int x;
    cin >> x;

    int diag = 1;
    while (x > diag) {
        x -= diag;
        diag++;
    }

    int p, q;
    if (diag % 2 == 0) {
        p = x;
        q = diag + 1 - x;
    } else {
        p = diag + 1 - x;
        q = x;
    }

    cout << p << '/' << q;
}
