import sys

input = sys.stdin.readline

s = input().rstrip()
print("".join(chr((ord(c) - ord("A") - 3) % 26 + ord("A")) for c in s))
