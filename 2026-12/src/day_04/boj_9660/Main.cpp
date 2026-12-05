#include <bits/stdc++.h>
using namespace std;

bool win[7] = {false, true, false, true, true, true, true};

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    long long n;
    cin >> n;
    cout << (win[n % 7] ? "SK" : "CY");
}
