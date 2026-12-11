import sys

input = sys.stdin.readline

total1 = sum(map(int, input().split()))
total2 = sum(map(int, input().split()))

print(max(total1, total2))
