#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    while (true) {
        vector<int> sides(3);
        for (int& x : sides) cin >> x;
        sort(sides.begin(), sides.end());

        if (sides[0] == 0) break;

        if (sides[0] + sides[1] <= sides[2]) {
            cout << "Invalid\n";
        } else {
            if (sides[0] == sides[1] && sides[1] == sides[2]) {
                cout << "Equilateral\n";
            } else if (sides[0] == sides[1] || sides[1] == sides[2] || sides[2] == sides[0]) {
                cout << "Isosceles\n";
            } else {
                cout << "Scalene\n";
            }
        }
    }
}
