package day_08.boj_9663;

import java.io.*;

public class Main {

    static int n;
    static boolean[] vis;
    static boolean[] diag1;
    static boolean[] diag2;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        n = Integer.parseInt(br.readLine());
        vis = new boolean[n];
        diag1 = new boolean[n * 2];
        diag2 = new boolean[n * 2];

        System.out.println(dfs(0));
    }

    static int dfs(int depth) {
        if (depth == n) return 1;
        int cnt = 0;

        for (int i = 0; i < n; i++) {
            if (vis[i] || diag1[depth + i] || diag2[depth - i + n]) continue;

            vis[i] = diag1[depth + i] = diag2[depth - i + n] = true;
            cnt += dfs(depth + 1);
            vis[i] = diag1[depth + i] = diag2[depth - i + n] = false;
        }

        return cnt;
    }
}
