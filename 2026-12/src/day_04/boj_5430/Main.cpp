#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int t;
    cin >> t;

    while (t--) {
        string p, line;
        int n;
        cin >> p >> n >> line;

        deque<string> dq;
        stringstream ss(line.substr(1, line.size() - 2));
        string token;
        while (getline(ss, token, ',')) {
            dq.push_back(token);
        }
        bool isRev = false;

        bool flag = true;
        for (char c : p) {
            if (c == 'R') {
                isRev = !isRev;
            } else {
                if (dq.empty()) {
                    flag = false;
                    break;
                }

                if (isRev) {
                    dq.pop_back();
                } else {
                    dq.pop_front();
                }
            }
        }

        if (flag) {
            if (isRev) reverse(dq.begin(), dq.end());

            cout << '[';
            while (!dq.empty()) {
                cout << dq.front();
                dq.pop_front();
                if (!dq.empty()) cout << ',';
            }
            cout << "]\n";
        } else {
            cout << "error\n";
        }
    }
}
