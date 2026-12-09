package day_07.boj_1182;

import java.io.*;
import java.util.*;

public class Main {

    static int n, s;
    static int[] arr;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        n = Integer.parseInt(st.nextToken());
        s = Integer.parseInt(st.nextToken());

        arr = new int[n];
        st = new StringTokenizer(br.readLine());
        for (int i = 0; i < n; i++) {
            arr[i] = Integer.parseInt(st.nextToken());
        }

        int ans = dfs(0, 0);
        if (s == 0) ans--;

        System.out.println(ans);
    }

    static int dfs(int sum, int depth) {
        if (depth == n) return sum == s ? 1 : 0;
        return dfs(sum + arr[depth], depth + 1) + dfs(sum, depth + 1);
    }
}
