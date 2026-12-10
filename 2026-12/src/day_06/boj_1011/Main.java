package day_06.boj_1011;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int x = Integer.parseInt(st.nextToken());
            int y = Integer.parseInt(st.nextToken());

            int n = (int) Math.sqrt(y - x);
            if (y - x == n * n) {
                sb.append(2 * n - 1).append("\n");
            } else if (y - x > n * (n + 1)) {
                sb.append(2 * n + 1).append("\n");
            } else {
                sb.append(2 * n).append("\n");
            }
        }

        System.out.println(sb);
    }
}
