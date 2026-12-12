#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string a, b;
    cin >> a >> b;

    replace(a.begin(), a.end(), '6', '5');
    replace(b.begin(), b.end(), '6', '5');
    int mn = stoi(a) + stoi(b);

    replace(a.begin(), a.end(), '5', '6');
    replace(b.begin(), b.end(), '5', '6');
    int mx = stoi(a) + stoi(b);

    cout << mn << ' ' << mx;
}
