import sys

input = sys.stdin.readline

s = input().rstrip()
print("SciCom" * s.count("S") + "Love" * s.count("L"))
