package day_06.boj_35479;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        int r = Integer.parseInt(st.nextToken());
        int g = Integer.parseInt(st.nextToken());
        int b = Integer.parseInt(st.nextToken());
        if (r == 0 && g == 0 && b == 0) {
            System.out.println("0 0 0 1");
            return;
        }

        double rp = r / 255.0;
        double gp = g / 255.0;
        double bp = b / 255.0;

        double k = 1 - Math.max(rp, Math.max(gp, bp));
        double c = (1 - rp - k) / (1 - k);
        double m = (1 - gp - k) / (1 - k);
        double y = (1 - bp - k) / (1 - k);

        System.out.println(c + " " + m + " " + y + " " + k);
    }
}
