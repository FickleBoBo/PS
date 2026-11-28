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

bool kmp(vector<int>& pi, string& s, string& p) {
    int cnt = 0;
    int j = 0;
    for (int i = 0; i < s.size(); i++) {
        while (j > 0 && s[i] != p[j]) j = pi[j - 1];
        if (s[i] == p[j]) j++;
        if (j == p.size()) {
            cnt++;
            if (cnt > 1) return false;
            j = pi[j - 1];
        }
    }

    return cnt == 1;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        string a, w, s;
        cin >> a >> w >> s;

        vector<char> prv(128);
        for (int i = 1; i < a.size(); i++) prv[a[i]] = a[i - 1];
        prv[a.front()] = a.back();

        vector<int> pi = failure(w);
        vector<int> res;
        for (int i = 0; i < a.size(); i++) {
            if (kmp(pi, s, w)) res.push_back(i);
            for (char& c : s) c = prv[c];
        }

        if (res.size() > 1) {
            cout << "ambiguous: ";
            for (int x : res) {
                cout << x << ' ';
            }
            cout << '\n';
        } else if (res.size() == 1) {
            cout << "unique: " << res[0] << '\n';
        } else {
            cout << "no solution\n";
        }
    }
}
