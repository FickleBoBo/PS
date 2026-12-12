package day_12.boj_1924;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        int x = Integer.parseInt(st.nextToken());
        int y = Integer.parseInt(st.nextToken());

        int[] days = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        String[] weeks = {"SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"};

        int res = y;
        for (int i = 1; i < x; i++) {
            res += days[i];
        }

        System.out.println(weeks[res % 7]);
    }
}
