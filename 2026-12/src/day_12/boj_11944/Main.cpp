#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m;
    cin >> n >> m;

    string s = to_string(n);
    string res;

    for (int i = 0; i < n; i++) {
        res += s;
    }

    cout << res.substr(0, m);
}
