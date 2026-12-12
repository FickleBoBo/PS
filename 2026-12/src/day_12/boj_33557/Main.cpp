#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        string a, b;
        cin >> a >> b;

        string s1 = to_string(stoll(a) * stoll(b));

        int len = max(a.size(), b.size());
        a = string(len - a.size(), '1') + a;
        b = string(len - b.size(), '1') + b;

        string s2;
        for (int i = 0; i < len; i++) {
            s2 += to_string((a[i] - '0') * (b[i] - '0'));
        }

        cout << (s1 == s2) << '\n';
    }
}
