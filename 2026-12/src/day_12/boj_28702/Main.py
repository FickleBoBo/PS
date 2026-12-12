import sys

input = sys.stdin.readline

s1 = input().rstrip()
s2 = input().rstrip()
s3 = input().rstrip()

if s1[0].isdigit():
    res = int(s1) + 3
elif s2[0].isdigit():
    res = int(s2) + 2
else:
    res = int(s3) + 1

if res % 3 == 0 and res % 5 == 0:
    print("FizzBuzz")
elif res % 3 == 0:
    print("Fizz")
elif res % 5 == 0:
    print("Buzz")
else:
    print(res)
