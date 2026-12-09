package day_07.boj_1439;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        char[] arr = br.readLine().toCharArray();

        int[] cnt = new int[2];
        cnt[arr[0] - '0']++;
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] != arr[i - 1]) cnt[arr[i] - '0']++;
        }

        System.out.println(Math.min(cnt[0], cnt[1]));
    }
}
