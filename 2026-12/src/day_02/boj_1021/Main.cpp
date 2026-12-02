#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m;
    cin >> n >> m;

    deque<int> dq(n);
    iota(dq.begin(), dq.end(), 1);

    int cnt = 0;
    while (m--) {
        int x;
        cin >> x;

        int pos = find(dq.begin(), dq.end(), x) - dq.begin();

        if (pos <= n / 2) {
            cnt += pos;
            rotate(dq.begin(), dq.begin() + pos, dq.end());
        } else {
            cnt += n - pos;
            rotate(dq.rbegin(), dq.rbegin() + (n - pos), dq.rend());
        }
        dq.pop_front();
        n--;
    }

    cout << cnt;
}
