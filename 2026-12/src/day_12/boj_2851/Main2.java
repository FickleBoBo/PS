package day_12.boj_2851;

import java.io.*;

public class Main2 {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int[] arr = new int[10];
        for (int i = 0; i < 10; i++) {
            arr[i] = Integer.parseInt(br.readLine());
        }

        int[] psum = new int[1 + 10];
        for (int i = 1; i <= 10; i++) {
            psum[i] = psum[i - 1] + arr[i - 1];
        }

        int ans = 0;
        int diff = 1000;
        for (int i = 1; i <= 10; i++) {
            if (Math.abs(psum[i] - 100) <= diff) {
                ans = psum[i];
                diff = Math.abs(psum[i] - 100);
            }
        }

        System.out.println(ans);
    }
}
