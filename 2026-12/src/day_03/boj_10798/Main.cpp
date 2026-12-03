#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string grid[5];
    for (string& s : grid) cin >> s;

    for (int j = 0; j < 15; j++) {
        for (int i = 0; i < 5; i++) {
            if (j < grid[i].size()) cout << grid[i][j];
        }
    }
}
