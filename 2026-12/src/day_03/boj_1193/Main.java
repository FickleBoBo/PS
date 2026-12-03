package day_03.boj_1193;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int x = Integer.parseInt(br.readLine());

        int diag = 1;
        while (x > diag) {
            x -= diag;
            diag++;
        }

        int p, q;
        if (diag % 2 == 0) {
            p = x;
            q = diag + 1 - x;
        } else {
            p = diag + 1 - x;
            q = x;
        }

        System.out.printf("%d/%d", p, q);
    }
}
