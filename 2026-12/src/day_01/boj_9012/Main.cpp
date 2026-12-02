#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        stack<char> st;
        bool flag = true;

        string s;
        cin >> s;

        for (char c : s) {
            if (c == '(') {
                st.push(c);
            } else {
                if (st.empty()) {
                    flag = false;
                    break;
                } else {
                    st.pop();
                }
            }
        }

        if (!st.empty()) flag = false;

        cout << (flag ? "YES\n" : "NO\n");
    }
}
