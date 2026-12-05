package day_04.boj_1018;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        int n = Integer.parseInt(st.nextToken());
        int m = Integer.parseInt(st.nextToken());

        char[][] grid = new char[n][m];
        for (int i = 0; i < n; i++) {
            grid[i] = br.readLine().toCharArray();
        }

        int min = 32;
        for (int r = 0; r <= n - 8; r++) {
            for (int c = 0; c <= m - 8; c++) {
                int cnt1 = 0;
                int cnt2 = 0;

                for (int i = r; i < r + 8; i++) {
                    for (int j = c; j < c + 8; j++) {
                        if ((i + j) % 2 == 0) {
                            if (grid[i][j] == 'B') {
                                cnt1++;
                            } else {
                                cnt2++;
                            }
                        } else {
                            if (grid[i][j] == 'W') {
                                cnt1++;
                            } else {
                                cnt2++;
                            }
                        }
                    }
                }

                min = Math.min(min, Math.min(cnt1, cnt2));
            }
        }

        System.out.println(min);
    }
}
