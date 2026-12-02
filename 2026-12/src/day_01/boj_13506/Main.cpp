#include <bits/stdc++.h>
using namespace std;

vector<int> failure(string& s) {
    vector<int> pi(s.size());
    int j = 0;
    for (int i = 1; i < s.size(); i++) {
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) pi[i] = ++j;
    }
    return pi;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string s;
    cin >> s;

    vector<int> pi = failure(s);

    int mx = 0;
    for (int i = 0; i < s.size() - 1; i++) {
        mx = max(mx, pi[i]);
    }

    int len = pi.back();
    while (len > mx) {
        len = pi[len - 1];
    }

    cout << (len ? s.substr(0, len) : "-1");
}
