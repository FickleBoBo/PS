#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    vector<int> ans;
    for (int i = 1; i <= 5; i++) {
        string s;
        cin >> s;
        if (s.contains("FBI")) ans.push_back(i);
    }

    if (ans.empty()) {
        cout << "HE GOT AWAY!";
    } else {
        for (int x : ans) {
            cout << x << ' ';
        }
    }
}
