import sys
from itertools import groupby

input = sys.stdin.readline

s = input().rstrip()

arr = [k for k, _ in groupby(s)]
print(min(arr.count("0"), arr.count("1")))
