#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    int div = 2;
    while (div * div <= n) {
        while (n % div == 0) {
            n /= div;
            cout << div << '\n';
        }
        div++;
    }
    if (n > 1) cout << n;
}
