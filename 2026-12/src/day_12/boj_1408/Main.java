package day_12.boj_1408;

import java.io.*;
import java.util.*;

public class Main {

    static final int DAY = 86400;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st;

        st = new StringTokenizer(br.readLine(), ":");
        int h1 = Integer.parseInt(st.nextToken());
        int m1 = Integer.parseInt(st.nextToken());
        int s1 = Integer.parseInt(st.nextToken());

        st = new StringTokenizer(br.readLine(), ":");
        int h2 = Integer.parseInt(st.nextToken());
        int m2 = Integer.parseInt(st.nextToken());
        int s2 = Integer.parseInt(st.nextToken());

        int diff = ((h2 - h1) * 3600 + (m2 - m1) * 60 + s2 - s1 + DAY) % DAY;
        int h = diff / 3600;
        int m = diff % 3600 / 60;
        int s = diff % 60;

        System.out.printf("%02d:%02d:%02d%n", h, m, s);
    }
}
