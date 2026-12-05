#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string s, k;
    cin >> s >> k;

    for (int i = 0; i <= 9; i++) {
        erase(s, '0' + i);
    }

    cout << s.contains(k);
}
