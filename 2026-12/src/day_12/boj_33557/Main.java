package day_12.boj_33557;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            String a = st.nextToken();
            String b = st.nextToken();

            String s1 = String.valueOf(Long.parseLong(a) * Long.parseLong(b));

            int len = Math.max(a.length(), b.length());
            a = "1".repeat(len - a.length()) + a;
            b = "1".repeat(len - b.length()) + b;

            StringBuilder tmp = new StringBuilder();
            for (int i = 0; i < len; i++) {
                tmp.append((a.charAt(i) - '0') * (b.charAt(i) - '0'));
            }

            String s2 = tmp.toString();

            if (s1.equals(s2)) {
                sb.append("1\n");
            } else {
                sb.append("0\n");
            }
        }

        System.out.println(sb);
    }
}
