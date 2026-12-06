#include <bits/stdc++.h>
using namespace std;

int bfs(int f, int s, int g, int u, int d) {
    queue<int> q;
    q.push(s);

    vector<bool> vis(1 + f);
    vis[s] = true;

    int dist = 0;

    while (!q.empty()) {
        int sz = q.size();
        while (sz--) {
            int cur = q.front();
            q.pop();

            if (cur == g) return dist;

            int up = cur + u;
            if (up <= f && !vis[up]) {
                q.push(up);
                vis[up] = true;
            }

            int down = cur - d;
            if (down >= 1 && !vis[down]) {
                q.push(down);
                vis[down] = true;
            }
        }

        dist++;
    }

    return -1;
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int f, s, g, u, d;
    cin >> f >> s >> g >> u >> d;

    int dist = bfs(f, s, g, u, d);
    if (dist != -1) {
        cout << dist;
    } else {
        cout << "use the stairs";
    }
}
