package day_12.boj_28702;

import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        String s1 = br.readLine();
        String s2 = br.readLine();
        String s3 = br.readLine();

        int res = 0;
        if (Character.isDigit(s1.charAt(0))) {
            res = Integer.parseInt(s1) + 3;
        } else if (Character.isDigit(s2.charAt(0))) {
            res = Integer.parseInt(s2) + 2;
        } else {
            res = Integer.parseInt(s3) + 1;
        }

        if (res % 3 == 0 && res % 5 == 0) {
            System.out.println("FizzBuzz");
        } else if (res % 3 == 0) {
            System.out.println("Fizz");
        } else if (res % 5 == 0) {
            System.out.println("Buzz");
        } else {
            System.out.println(res);
        }
    }
}
