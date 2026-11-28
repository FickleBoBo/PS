package day_29.boj_6996;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            String a = st.nextToken();
            String b = st.nextToken();

            if (isAnagram(a, b)) {
                sb.append(a).append(" & ").append(b).append(" are anagrams.\n");
            } else {
                sb.append(a).append(" & ").append(b).append(" are NOT anagrams.\n");
            }
        }

        System.out.println(sb);
    }

    static boolean isAnagram(String a, String b) {
        int[] cnt = new int[26];
        for (char c : a.toCharArray()) {
            cnt[c - 'a']++;
        }
        for (char c : b.toCharArray()) {
            cnt[c - 'a']--;
        }
        for (int x : cnt) {
            if (x != 0) return false;
        }
        return true;
    }
}
