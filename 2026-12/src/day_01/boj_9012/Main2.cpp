#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        int cnt = 0;
        bool flag = true;

        string s;
        cin >> s;

        for (char c : s) {
            if (c == '(') {
                cnt++;
            } else {
                if (cnt == 0) {
                    flag = false;
                    break;
                } else {
                    cnt--;
                }
            }
        }

        if (cnt) flag = false;

        cout << (flag ? "YES\n" : "NO\n");
    }
}
