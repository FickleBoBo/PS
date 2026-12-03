package day_03.boj_10798;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        String[] grid = new String[5];
        for (int i = 0; i < 5; i++) {
            grid[i] = br.readLine();
        }

        for (int j = 0; j < 15; j++) {
            for (int i = 0; i < 5; i++) {
                if (j < grid[i].length()) sb.append(grid[i].charAt(j));
            }
        }

        System.out.println(sb);
    }
}
