package day_07.boj_2935;

import java.io.*;
import java.math.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        BigInteger a = new BigInteger(br.readLine());
        char op = br.readLine().charAt(0);
        BigInteger b = new BigInteger(br.readLine());

        if (op == '+') {
            System.out.println(a.add(b));
        } else {
            System.out.println(a.multiply(b));
        }
    }
}
