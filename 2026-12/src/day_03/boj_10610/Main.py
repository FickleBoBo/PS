import sys

input = sys.stdin.readline

s = input().rstrip()
total = 0
has0 = False

for c in s:
    total += int(c)
    if c == "0":
        has0 = True

if total % 3 == 0 and has0:
    print("".join(sorted(s, reverse=True)))
else:
    print(-1)
