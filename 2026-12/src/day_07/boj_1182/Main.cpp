#include <bits/stdc++.h>
using namespace std;

int n, s;
int arr[20];

int dfs(int sum, int depth) {
    if (depth == n) return sum == s;
    return dfs(sum + arr[depth], depth + 1) + dfs(sum, depth + 1);
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    cin >> n >> s;
    for (int i = 0; i < n; i++) cin >> arr[i];

    int ans = dfs(0, 0);
    if (s == 0) ans--;

    cout << ans;
}
