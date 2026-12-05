package day_04.boj_2756;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            int p1 = 0;
            int p2 = 0;

            StringTokenizer st = new StringTokenizer(br.readLine());
            for (int i = 0; i < 3; i++) {
                p1 += getPoint(dist(Double.parseDouble(st.nextToken()), Double.parseDouble(st.nextToken())));
            }
            for (int i = 0; i < 3; i++) {
                p2 += getPoint(dist(Double.parseDouble(st.nextToken()), Double.parseDouble(st.nextToken())));
            }

            String res;
            if (p1 > p2) {
                res = "PLAYER 1 WINS.";
            } else if (p1 < p2) {
                res = "PLAYER 2 WINS.";
            } else {
                res = "TIE.";
            }

            sb.append("SCORE: ").append(p1).append(" to ").append(p2).append(", ").append(res).append("\n");
        }

        System.out.println(sb);
    }

    static double dist(double x, double y) {
        return Math.sqrt(x * x + y * y);
    }

    static int getPoint(double dist) {
        if (dist <= 3) return 100;
        if (dist <= 6) return 80;
        if (dist <= 9) return 60;
        if (dist <= 12) return 40;
        if (dist <= 15) return 20;
        return 0;
    }
}
