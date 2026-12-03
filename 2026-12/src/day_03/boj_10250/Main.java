package day_03.boj_10250;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int h = Integer.parseInt(st.nextToken());
            st.nextToken();
            int n = Integer.parseInt(st.nextToken()) - 1;

            if (n / h + 1 >= 10) {
                sb.append(n % h + 1).append(n / h + 1).append("\n");
            } else {
                sb.append(n % h + 1).append(0).append(n / h + 1).append("\n");
            }
        }

        System.out.println(sb);
    }
}
