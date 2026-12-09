#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    vector<int> v(n);
    for (int& x : v) cin >> x;
    sort(v.rbegin(), v.rend());

    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += v[i] * (i + 1);
    }

    cout << sum;
}
