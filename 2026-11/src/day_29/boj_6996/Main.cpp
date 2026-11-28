#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        string a, b;
        cin >> a >> b;
        cout << a << " & " << b;

        sort(a.begin(), a.end());
        sort(b.begin(), b.end());

        if (a == b) {
            cout << " are anagrams.\n";
        } else {
            cout << " are NOT anagrams.\n";
        }
    }
}
