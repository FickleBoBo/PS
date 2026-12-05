#include <bits/stdc++.h>
using namespace std;

double lowerBound(double x, double y, double c) {
    double lo = 0, hi = min(x, y);
    while (hi - lo > 1e-3) {
        double mid = (lo + hi) / 2;

        double h1 = sqrt(x * x - mid * mid);
        double h2 = sqrt(y * y - mid * mid);

        if (c < h1 * h2 / (h1 + h2)) {
            lo = mid;
        } else {
            hi = mid;
        }
    }

    return lo;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    double x, y, c;
    cin >> x >> y >> c;
    cout << lowerBound(x, y, c);
}
