#include <bits/stdc++.h>
using namespace std;

const int MAX_N = 1 + 4'000'000;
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

    int n;
    cin >> n;

    if (n == 1) {
        cout << 0;
        return 0;
    }

    sieve(n);

    vector<int> primes;
    for (int i = 2; i <= n; i++) {
        if (isPrime[i]) primes.push_back(i);
    }

    int l = 0, r = 0;
    int sum = 0;
    int cnt = 0;

    while (true) {
        if (sum < n) {
            sum += primes[r++];
        } else {
            if (sum == n) cnt++;
            sum -= primes[l++];
        }

        if (r == primes.size() && sum < n) break;
    }

    cout << cnt;
}
