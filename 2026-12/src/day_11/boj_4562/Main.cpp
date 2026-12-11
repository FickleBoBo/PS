#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    while (n--) {
        int x, y;
        cin >> x >> y;
        cout << (x >= y ? "MMM BRAINS\n" : "NO BRAINS\n");
    }
}
