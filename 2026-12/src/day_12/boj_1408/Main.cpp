#include <bits/stdc++.h>
using namespace std;

const int DAY = 86400;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int h1, m1, s1, h2, m2, s2;
    char c;
    cin >> h1 >> c >> m1 >> c >> s1 >> h2 >> c >> m2 >> c >> s2;

    int diff = ((h2 - h1) * 3600 + (m2 - m1) * 60 + s2 - s1 + DAY) % DAY;
    int h = diff / 3600;
    int m = diff % 3600 / 60;
    int s = diff % 60;

    cout << format("{:02}:{:02}:{:02}", h, m, s);
}
