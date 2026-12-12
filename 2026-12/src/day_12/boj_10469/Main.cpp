#include <bits/stdc++.h>
using namespace std;

bool row[8];
bool col[8];
bool diag1[16];
bool diag2[16];

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int cnt = 0;
    bool flag = true;
    for (int i = 0; i < 8; i++) {
        string s;
        cin >> s;

        for (int j = 0; j < 8; j++) {
            if (s[j] == '.') continue;

            if (row[i] || col[j] || diag1[i + j] || diag2[i - j + 8]) flag = false;
            row[i] = col[j] = diag1[i + j] = diag2[i - j + 8] = true;
            cnt++;
        }
    }

    cout << (flag && cnt == 8 ? "valid" : "invalid");
}
