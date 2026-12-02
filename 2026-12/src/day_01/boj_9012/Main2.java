package day_01.boj_9012;

import java.io.*;

public class Main2 {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            int cnt = 0;
            boolean flag = true;

            String s = br.readLine();
            for (char c : s.toCharArray()) {
                if (c == '(') {
                    cnt++;
                } else {
                    if (cnt == 0) {
                        flag = false;
                        break;
                    } else {
                        cnt--;
                    }
                }
            }

            if (cnt != 0) flag = false;

            bw.write(flag ? "YES\n" : "NO\n");
        }

        bw.flush();
    }
}
