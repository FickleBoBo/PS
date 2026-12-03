package day_03.boj_1016;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        long min = Long.parseLong(st.nextToken());
        long max = Long.parseLong(st.nextToken());

        boolean[] chk = new boolean[(int) (max - min + 1)];
        Arrays.fill(chk, true);

        for (long i = 2; i * i <= max; i++) {
            long sq = i * i;
            long q = (min + sq - 1) / sq;

            for (long j = sq * q; j <= max; j += sq) {
                chk[(int) (j - min)] = false;
            }
        }

        int cnt = 0;
        for (boolean flag : chk) {
            if (flag) cnt++;
        }

        System.out.println(cnt);
    }
}
