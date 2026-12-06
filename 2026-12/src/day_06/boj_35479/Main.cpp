#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int r, g, b;
    cin >> r >> g >> b;

    if (r == 0 && g == 0 && b == 0) {
        cout << "0 0 0 1";
        return 0;
    }

    double rp = r / 255.0;
    double gp = g / 255.0;
    double bp = b / 255.0;

    double k = 1 - max({rp, gp, bp});
    double c = (1 - rp - k) / (1 - k);
    double m = (1 - gp - k) / (1 - k);
    double y = (1 - bp - k) / (1 - k);

    cout << fixed << setprecision(9) << c << ' ' << m << ' ' << y << ' ' << k;
}
