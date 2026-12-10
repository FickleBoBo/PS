#include <bits/stdc++.h>
using namespace std;

const int MAX = 3'000'000;
int fibo[31] = {1,     2,     3,      5,      8,      13,     21,     34,      55,     89,    144,
                233,   377,   610,    987,    1597,   2584,   4181,   6765,    10946,  17711, 28657,
                46368, 75025, 121393, 196418, 317811, 514229, 832040, 1346269, 2178309};
int grundy[1 + MAX];

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    for (int i = 1; i <= MAX; i++) {
        vector<bool> seen(16);
        for (int x : fibo) {
            if (i < x) break;
            seen[grundy[i - x]] = true;
        }

        int g = 0;
        while (seen[g]) g++;
        grundy[i] = g;
    }

    int nimSum = 0;
    while (n--) {
        int x;
        cin >> x;
        nimSum ^= grundy[x];
    }

    cout << (nimSum ? "koosaga" : "cubelover");
}
