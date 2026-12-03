#include <bits/stdc++.h>
using namespace std;

bool isPrime[1 + 1000];

int sieve(int n, int k) {
    fill(isPrime, isPrime + n + 1, true);
    isPrime[0] = isPrime[1] = false;
    int cnt = 0;

    for (int i = 2; i <= n; i++) {
        if (isPrime[i]) {
            cnt++;
            if (cnt == k) return i;

            for (int j = i * i; j <= n; j += i) {
                if (isPrime[j]) {
                    isPrime[j] = false;

                    cnt++;
                    if (cnt == k) return j;
                }
            }
        }
    }

    return -1;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, k;
    cin >> n >> k;
    cout << sieve(n, k);
}
