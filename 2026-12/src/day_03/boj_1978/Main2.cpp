#include <bits/stdc++.h>
using namespace std;

const int MAX = 1000;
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

    int n;
    cin >> n;

    sieve(MAX);
    int cnt = 0;

    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (isPrime[x]) cnt++;
    }

    cout << cnt;
}
