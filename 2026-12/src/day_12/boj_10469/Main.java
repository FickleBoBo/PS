package day_12.boj_10469;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        boolean[] row = new boolean[8];
        boolean[] col = new boolean[8];
        boolean[] diag1 = new boolean[16];
        boolean[] diag2 = new boolean[16];

        int cnt = 0;
        boolean flag = true;
        for (int i = 0; i < 8; i++) {
            String s = br.readLine();

            for (int j = 0; j < 8; j++) {
                if (s.charAt(j) == '.') continue;

                if (row[i] || col[j] || diag1[i + j] || diag2[i - j + 8]) flag = false;
                row[i] = col[j] = diag1[i + j] = diag2[i - j + 8] = true;
                cnt++;
            }
        }

        System.out.println(flag && cnt == 8 ? "valid" : "invalid");
    }
}
