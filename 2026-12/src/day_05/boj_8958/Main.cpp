#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        string s;
        cin >> s;

        int sum = 0, cnt = 0;
        for (char c : s) {
            cnt = c == 'O' ? cnt + 1 : 0;
            sum += cnt;
        }

        cout << sum << '\n';
    }
}
