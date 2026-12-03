package day_03.boj_11653;

import java.io.*;

public class Main2 {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int n = Integer.parseInt(br.readLine());
        int div = 2;

        while (div * div <= n) {
            while (n % div == 0) {
                n /= div;
                sb.append(div).append("\n");
            }
            div++;
        }
        if (n > 1) sb.append(n);

        System.out.println(sb);
    }
}
