#include <bits/stdc++.h>
using namespace std;

const long long BASE = 1'000'000'000'000;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    vector<long long> v = {1};

    for (int i = 1; i <= n; i++) {
        long long carry = 0;
        for (long long& x : v) {
            carry += x * i;
            x = carry % BASE;
            carry /= BASE;
        }
        while (carry > 0) {
            v.push_back(carry % BASE);
            carry /= BASE;
        }
    }

    cout << v.back();
    for (int i = v.size() - 2; i >= 0; i--) {
        cout << string(12 - to_string(v[i]).size(), '0') << v[i];
    }
}
