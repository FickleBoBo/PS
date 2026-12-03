package day_03.boj_10610;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        String s = br.readLine();
        char[] arr = s.toCharArray();
        int sum = 0;
        boolean has0 = false;

        for (char c : arr) {
            sum += c - '0';
            if (c == '0') has0 = true;
        }

        if (sum % 3 == 0 && has0) {
            Arrays.sort(arr);
            sb.append(arr).reverse();
        } else {
            sb.append(-1);
        }

        System.out.println(sb);
    }
}
