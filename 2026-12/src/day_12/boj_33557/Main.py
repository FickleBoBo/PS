import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    a, b = input().split()
    length = max(len(a), len(b))

    s1 = str(int(a) * int(b))
    s2 = "".join(str(int(x) * int(y)) for x, y in zip(a.rjust(length, "1"), b.rjust(length, "1")))

    print(int(s1 == s2))
