#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string s1, s2, s3;
    cin >> s1 >> s2 >> s3;

    int res = 0;
    if (isdigit(s1[0])) {
        res = stoi(s1) + 3;
    } else if (isdigit(s2[0])) {
        res = stoi(s2) + 2;
    } else {
        res = stoi(s3) + 1;
    }

    if (res % 3 == 0 && res % 5 == 0) {
        cout << "FizzBuzz";
    } else if (res % 3 == 0) {
        cout << "Fizz";
    } else if (res % 5 == 0) {
        cout << "Buzz";
    } else {
        cout << res;
    }
}
