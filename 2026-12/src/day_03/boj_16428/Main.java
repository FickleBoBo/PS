package day_03.boj_16428;

import java.io.*;
import java.math.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());

        BigInteger a = new BigInteger(st.nextToken());
        BigInteger b = new BigInteger(st.nextToken());

        BigInteger r = a.mod(b.abs());
        BigInteger q = a.subtract(r).divide(b);

        System.out.println(q);
        System.out.println(r);
    }
}
