package day_04.boj_5430;

import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            String p = br.readLine();
            br.readLine();

            StringTokenizer st = new StringTokenizer(br.readLine(), "[,]");
            Deque<String> dq = new ArrayDeque<>();
            while (st.hasMoreTokens()) {
                dq.offerLast(st.nextToken());
            }
            boolean isRev = false;

            boolean flag = true;
            for (char c : p.toCharArray()) {
                if (c == 'R') {
                    isRev = !isRev;
                } else {
                    if (dq.isEmpty()) {
                        flag = false;
                        break;
                    }

                    if (isRev) {
                        dq.pollLast();
                    } else {
                        dq.pollFirst();
                    }
                }
            }

            if (flag) {
                sb.append("[");
                while (!dq.isEmpty()) {
                    sb.append(isRev ? dq.pollLast() : dq.pollFirst());
                    if (!dq.isEmpty()) sb.append(",");
                }
                sb.append("]\n");
            } else {
                sb.append("error\n");
            }
        }

        System.out.println(sb);
    }
}
