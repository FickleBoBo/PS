#include <bits/stdc++.h>
using namespace std;

int n;
bool vis[14];
bool diag1[28];
bool diag2[28];

int dfs(int depth) {
    if (depth == n) return 1;
    int cnt = 0;

    for (int i = 0; i < n; i++) {
        if (vis[i] || diag1[depth + i] || diag2[depth - i + n]) continue;

        vis[i] = diag1[depth + i] = diag2[depth - i + n] = true;
        cnt += dfs(depth + 1);
        vis[i] = diag1[depth + i] = diag2[depth - i + n] = false;
    }

    return cnt;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    cin >> n;
    cout << dfs(0);
}
