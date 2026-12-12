#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    vector<int> v(10);
    for (int& x : v) cin >> x;

    int sum = 0;
    for (int i = 0; i < 10; i++) {
        if (sum + v[i] > 100 && 100 - sum < sum + v[i] - 100) break;
        sum += v[i];
    }

    cout << sum;
}
