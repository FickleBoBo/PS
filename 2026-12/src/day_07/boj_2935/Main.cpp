#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    string a, b;
    char op;
    cin >> a >> op >> b;

    if (op == '+') {
        if (a.size() < b.size()) swap(a, b);
        a[a.size() - b.size()]++;
        cout << a;
    } else {
        cout << a << b.substr(1);
    }
}
