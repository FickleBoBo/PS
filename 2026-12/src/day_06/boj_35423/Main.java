package day_06.boj_35423;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int cntS = 0, cntL = 0;
        for (char c : br.readLine().toCharArray()) {
            if (c == 'S') {
                cntS++;
            } else if (c == 'L') {
                cntL++;
            }
        }

        System.out.println("SciCom".repeat(cntS) + "Love".repeat(cntL));
    }
}
