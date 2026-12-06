package day_06.boj_35454;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            int n = Integer.parseInt(br.readLine());
            if (n % 3 == 0) {
                sb.append(1L << (n / 3)).append("\n");
            } else {
                sb.append("0\n");
            }
        }

        System.out.println(sb);
    }
}
