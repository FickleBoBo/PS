#include <bits/stdc++.h>
using namespace std;

const int MAX_N = 1 + 1'000'000;
bool isPrime[MAX_N];

void sieve(int n) {
    fill(isPrime, isPrime + n + 1, true);
    isPrime[0] = isPrime[1] = false;

    for (int i = 2; i * i <= n; i++) {
        if (isPrime[i]) {
            for (int j = i * i; j <= n; j += i) {
                isPrime[j] = false;
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int m, n;
    cin >> m >> n;

    sieve(n);

    for (int i = m; i <= n; i++) {
        if (isPrime[i]) cout << i << '\n';
    }
}
