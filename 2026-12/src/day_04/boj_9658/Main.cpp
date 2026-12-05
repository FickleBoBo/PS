#include <bits/stdc++.h>
using namespace std;

bool win[1 + 1000] = {true};

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    for (int i = 1; i <= n; i++) {
        for (int k : {1, 3, 4}) {
            if (i >= k && !win[i - k]) {
                win[i] = true;
                break;
            }
        }
    }

    cout << (win[n] ? "SK" : "CY");
}
