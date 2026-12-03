package day_03.boj_1963;

import java.io.*;
import java.util.*;

public class Main {

    static final int MAX = 9999;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        boolean[] isPrime = sieve(MAX);

        int t = Integer.parseInt(br.readLine());
        while (t-- > 0) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int a = Integer.parseInt(st.nextToken());
            int b = Integer.parseInt(st.nextToken());

            int dist = bfs(a, b, isPrime);
            if (dist == -1) {
                sb.append("Impossible\n");
            } else {
                sb.append(dist).append("\n");
            }
        }

        System.out.println(sb);
    }

    static boolean[] sieve(int n) {
        boolean[] isPrime = new boolean[1 + n];
        Arrays.fill(isPrime, true);
        isPrime[0] = isPrime[1] = false;

        for (int i = 2; i * i <= n; i++) {
            if (isPrime[i]) {
                for (int j = i * i; j <= n; j += i) {
                    isPrime[j] = false;
                }
            }
        }
        return isPrime;
    }

    static int bfs(int a, int b, boolean[] isPrime) {
        Queue<Integer> q = new ArrayDeque<>();
        q.offer(a);

        boolean[] vis = new boolean[1 + MAX];
        vis[a] = true;

        int dist = 0;

        while (!q.isEmpty()) {
            int sz = q.size();
            while (sz-- > 0) {
                int cur = q.poll();
                if (cur == b) return dist;

                for (int i = 0; i < 10; i++) {
                    int n1 = cur / 10 * 10 + i;
                    int n2 = cur / 100 * 100 + i * 10 + cur % 10;
                    int n3 = cur / 1000 * 1000 + i * 100 + cur % 100;
                    int n4 = i * 1000 + cur % 1000;

                    if (isPrime[n1] && !vis[n1]) {
                        q.offer(n1);
                        vis[n1] = true;
                    }

                    if (isPrime[n2] && !vis[n2]) {
                        q.offer(n2);
                        vis[n2] = true;
                    }

                    if (isPrime[n3] && !vis[n3]) {
                        q.offer(n3);
                        vis[n3] = true;
                    }

                    if (n4 >= 1000 && isPrime[n4] && !vis[n4]) {
                        q.offer(n4);
                        vis[n4] = true;
                    }
                }
            }

            dist++;
        }

        return -1;
    }
}
