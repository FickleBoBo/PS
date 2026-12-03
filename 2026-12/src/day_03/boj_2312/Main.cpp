#include <bits/stdc++.h>
using namespace std;

const int MAX = 100000;
bool isPrime[1 + MAX];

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

    sieve(MAX);

    vector<int> primes;
    for (int i = 2; i <= MAX; i++) {
        if (isPrime[i]) primes.push_back(i);
    }

    int t;
    cin >> t;

    while (t--) {
        int n;
        cin >> n;

        for (int p : primes) {
            if (p * p > n) break;

            int cnt = 0;
            while (n % p == 0) {
                n /= p;
                cnt++;
            }

            if (cnt > 0) cout << p << ' ' << cnt << '\n';
        }

        if (n > 1) cout << n << ' ' << 1 << '\n';
    }
}
