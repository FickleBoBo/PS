import sys

input = sys.stdin.readline

input()
words = input().split()

st = {s for s in words if s.endswith("Cheese")}
print("yummy" if len(st) >= 4 else "sad")
