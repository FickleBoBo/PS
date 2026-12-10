#include <bits/stdc++.h>
using namespace std;

int diff[5] = {4, 12, 4, 4, 10};

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m;
    cin >> n >> m;

    unordered_set<int> pos = {0, 1, 2, 6, 10, 16, 22, 26, 30, 36, 40};
    int cur = 40;
    int idx = 0;
    while (cur < 100000) {
        cur += diff[idx];
        pos.insert(cur);
        idx = (idx + 1) % 5;
    }

    cout << (pos.contains(n) && pos.contains(m) ? "hs" : "sh");
}
