#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int a, b;
    cin >> a >> b;

    cout << a / b << '.';

    int rem = a % b;
    for (int i = 0; i < 1000; i++) {
        rem *= 10;
        cout << rem / b;
        rem %= b;
    }
}
