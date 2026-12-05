import sys

input = sys.stdin.readline

grade = input().rstrip()

score = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
ans = score[grade[0]]

if grade[-1] == "+":
    ans += 0.3
elif grade[-1] == "-":
    ans -= 0.3

print(f"{ans:.1f}")
