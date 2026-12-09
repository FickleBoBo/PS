#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string s;
    cin >> s;

    int sum = 10;
    for (int i = 1; i < s.size(); i++) {
        if (s[i - 1] == s[i]) {
            sum += 5;
        } else {
            sum += 10;
        }
    }

    cout << sum;
}
