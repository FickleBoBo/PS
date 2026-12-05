package day_05.boj_11557;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            int n = Integer.parseInt(br.readLine());

            String ans = "";
            int max = -1;
            while (n-- > 0) {
                StringTokenizer st = new StringTokenizer(br.readLine());
                String name = st.nextToken();
                int amount = Integer.parseInt(st.nextToken());
                if (amount > max) {
                    max = amount;
                    ans = name;
                }
            }

            sb.append(ans).append("\n");
        }

        System.out.print(sb);
    }
}
