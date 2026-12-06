#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string s;
    cin >> s;

    int cntS = count(s.begin(), s.end(), 'S');
    int cntL = count(s.begin(), s.end(), 'L');

    for (int i = 0; i < cntS; i++) cout << "SciCom";
    for (int i = 0; i < cntL; i++) cout << "Love";
}
