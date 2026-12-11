package day_10.boj_10163;

import java.io.*;
import java.util.*;

public class Main {

    static final int MAX = 1001;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int[][] grid = new int[MAX][MAX];

        int n = Integer.parseInt(br.readLine());
        for (int i = 1; i <= n; i++) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int sr = Integer.parseInt(st.nextToken());
            int sc = Integer.parseInt(st.nextToken());
            int rlen = Integer.parseInt(st.nextToken());
            int clen = Integer.parseInt(st.nextToken());

            for (int r = sr; r < sr + rlen; r++) {
                for (int c = sc; c < sc + clen; c++) {
                    grid[r][c] = i;
                }
            }
        }

        int[] cnt = new int[1 + n];
        for (int r = 0; r < MAX; r++) {
            for (int c = 0; c < MAX; c++) {
                cnt[grid[r][c]]++;
            }
        }

        for (int i = 1; i <= n; i++) {
            sb.append(cnt[i]).append("\n");
        }

        System.out.print(sb);
    }
}
