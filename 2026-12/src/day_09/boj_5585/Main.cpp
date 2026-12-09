#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    int res = 1000 - n;
    cout << res / 500 + res % 500 / 100 + res % 100 / 50 + res % 50 / 10 + res % 10 / 5 + res % 5;
}
