package day_08.boj_3985;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int l = Integer.parseInt(br.readLine());
        int n = Integer.parseInt(br.readLine());

        int[] arr = new int[1 + l];
        int ans1 = 0;
        int max = 0;
        for (int i = 1; i <= n; i++) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int s = Integer.parseInt(st.nextToken());
            int e = Integer.parseInt(st.nextToken());

            if (e - s + 1 > max) {
                max = e - s + 1;
                ans1 = i;
            }

            for (int j = s; j <= e; j++) {
                if (arr[j] == 0) arr[j] = i;
            }
        }

        int[] cnt = new int[1 + n];
        for (int x : arr) {
            cnt[x]++;
        }

        int ans2 = 0;
        max = 0;
        for (int i = 1; i <= n; i++) {
            if (cnt[i] > max) {
                max = cnt[i];
                ans2 = i;
            }
        }

        System.out.println(ans1);
        System.out.println(ans2);
    }
}
