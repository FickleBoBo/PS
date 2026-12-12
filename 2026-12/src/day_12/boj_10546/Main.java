package day_12.boj_10546;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        Map<String, Integer> cnt = new HashMap<>();

        int n = Integer.parseInt(br.readLine());
        for (int i = 0; i < n; i++) {
            String s = br.readLine();
            cnt.put(s, cnt.getOrDefault(s, 0) + 1);
        }
        for (int i = 0; i < n - 1; i++) {
            String s = br.readLine();
            cnt.put(s, cnt.get(s) - 1);
        }

        for (Map.Entry<String, Integer> e : cnt.entrySet()) {
            if (e.getValue() == 1) {
                System.out.println(e.getKey());
                return;
            }
        }
    }
}
