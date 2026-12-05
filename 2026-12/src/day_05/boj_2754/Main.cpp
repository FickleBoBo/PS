#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string grade;
    cin >> grade;

    double ans = 0;

    if (grade.front() == 'A') {
        ans += 4;
    } else if (grade.front() == 'B') {
        ans += 3;
    } else if (grade.front() == 'C') {
        ans += 2;
    } else if (grade.front() == 'D') {
        ans += 1;
    }

    if (grade.back() == '+') {
        ans += 0.3;
    } else if (grade.back() == '-') {
        ans -= 0.3;
    }

    cout << fixed << setprecision(1) << ans;
}
