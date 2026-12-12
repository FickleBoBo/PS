package day_12.boj_21867;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        br.readLine();
        String s = br.readLine();

        for (char c : s.toCharArray()) {
            if (c == 'J' || c == 'A' || c == 'V') continue;
            sb.append(c);
        }

        if (sb.length() == 0) {
            System.out.println("nojava");
        } else {
            System.out.println(sb);
        }
    }
}
