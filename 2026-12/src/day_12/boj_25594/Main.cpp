#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    map<char, string> mp;

    mp['a'] = "aespa";
    mp['b'] = "baekjoon";
    mp['c'] = "cau";
    mp['d'] = "debug";
    mp['e'] = "edge";
    mp['f'] = "firefox";
    mp['g'] = "golang";
    mp['h'] = "haegang";
    mp['i'] = "iu";
    mp['j'] = "java";
    mp['k'] = "kotlin";
    mp['l'] = "lol";
    mp['m'] = "mips";
    mp['n'] = "null";
    mp['o'] = "os";
    mp['p'] = "python";
    mp['q'] = "query";
    mp['r'] = "roka";
    mp['s'] = "solvedac";
    mp['t'] = "tod";
    mp['u'] = "unix";
    mp['v'] = "virus";
    mp['w'] = "whale";
    mp['x'] = "xcode";
    mp['y'] = "yahoo";
    mp['z'] = "zebra";

    string s;
    cin >> s;

    string res;
    bool flag = true;

    for (int i = 0; i < s.size(); i++) {
        string& code = mp[s[i]];

        if (s.compare(i, code.size(), code) != 0) {
            flag = false;
            break;
        }

        res += s[i];
        i += code.size() - 1;
    }

    if (flag) {
        cout << "It's HG!\n" << res << '\n';
    } else {
        cout << "ERROR!\n";
    }
}
