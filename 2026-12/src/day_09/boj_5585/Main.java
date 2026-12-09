package day_09.boj_5585;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int n = Integer.parseInt(br.readLine());

        int res = 1000 - n;
        System.out.println(res / 500 + res % 500 / 100 + res % 100 / 50 + res % 50 / 10 + res % 10 / 5 + res % 5);
    }
}
