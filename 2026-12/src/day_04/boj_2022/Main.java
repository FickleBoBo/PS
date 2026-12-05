package day_04.boj_2022;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        double x = Double.parseDouble(st.nextToken());
        double y = Double.parseDouble(st.nextToken());
        double c = Double.parseDouble(st.nextToken());

        System.out.println(lowerBound(x, y, c));
    }

    static double lowerBound(double x, double y, double c) {
        double lo = 0, hi = Math.min(x, y);
        while (hi - lo > 1e-3) {
            double mid = (lo + hi) / 2;

            double h1 = Math.sqrt(x * x - mid * mid);
            double h2 = Math.sqrt(y * y - mid * mid);

            if (c < h1 * h2 / (h1 + h2)) {
                lo = mid;
            } else {
                hi = mid;
            }
        }

        return lo;
    }
}
