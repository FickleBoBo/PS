import sys

input = sys.stdin.readline

while True:
    line = input().rstrip()
    if line == "#":
        break

    print(sum(c in "aeiouAEIOU" for c in line))
