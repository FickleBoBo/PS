#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, m, c;
    cin >> n >> m >> c;

    vector<int> v(n);
    for (int& x : v) cin >> x;

    deque<int> minDq, maxDq;
    bool hasSilence = false;

    for (int i = 0; i < n; i++) {
        if (!minDq.empty() && minDq.front() == (i - m)) {
            minDq.pop_front();
        }

        while (!minDq.empty() && v[i] <= v[minDq.back()]) {
            minDq.pop_back();
        }
        minDq.push_back(i);

        if (!maxDq.empty() && maxDq.front() == (i - m)) {
            maxDq.pop_front();
        }

        while (!maxDq.empty() && v[i] >= v[maxDq.back()]) {
            maxDq.pop_back();
        }
        maxDq.push_back(i);

        if ((i >= m - 1) && (v[maxDq.front()] - v[minDq.front()] <= c)) {
            cout << i - m + 2 << '\n';
            hasSilence = true;
        }
    }

    if (!hasSilence) cout << "NONE";
}
