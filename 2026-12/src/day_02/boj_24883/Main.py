import sys

input = sys.stdin.readline

s = input().rstrip()
print("Naver D2" if s == "N" or s == "n" else "Naver Whale")
