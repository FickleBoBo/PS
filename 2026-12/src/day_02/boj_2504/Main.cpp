#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    stack<char> st;
    int sum = 0;
    int mul = 1;

    string s;
    cin >> s;
    char prv = '\0';

    for (char c : s) {
        if (c == '(') {
            mul *= 2;
            st.push(c);
        } else if (c == '[') {
            mul *= 3;
            st.push(c);
        } else if (c == ')') {
            if (st.empty() || st.top() != '(') {
                cout << 0;
                return 0;
            }

            if (prv == '(') sum += mul;
            mul /= 2;
            st.pop();
        } else {
            if (st.empty() || st.top() != '[') {
                cout << 0;
                return 0;
            }

            if (prv == '[') sum += mul;
            mul /= 3;
            st.pop();
        }

        prv = c;
    }

    if (st.empty()) {
        cout << sum;
    } else {
        cout << 0;
    }
}
