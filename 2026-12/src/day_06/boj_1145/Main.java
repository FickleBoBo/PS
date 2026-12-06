package day_06.boj_1145;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        int[] arr = new int[5];
        for (int i = 0; i < 5; i++) {
            arr[i] = Integer.parseInt(st.nextToken());
        }

        int ans = 1;
        while (true) {
            int cnt = 0;
            for (int x : arr) {
                if (ans % x == 0) cnt++;
            }

            if (cnt >= 3) break;
            ans++;
        }

        System.out.println(ans);
    }
}
