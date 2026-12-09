package day_07.boj_7567;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        String s = br.readLine();

        int sum = 10;
        for (int i = 1; i < s.length(); i++) {
            if (s.charAt(i - 1) == s.charAt(i)) {
                sum += 5;
            } else {
                sum += 10;
            }
        }

        System.out.println(sum);
    }
}
