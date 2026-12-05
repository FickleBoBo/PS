import math
import sys

input = sys.stdin.readline


def get_point(dist):
    if dist <= 3:
        return 100
    if dist <= 6:
        return 80
    if dist <= 9:
        return 60
    if dist <= 12:
        return 40
    if dist <= 15:
        return 20
    return 0


t = int(input())
for _ in range(t):
    arr = list(map(float, input().split()))

    p1, p2 = 0, 0
    for i in range(0, 6, 2):
        p1 += get_point(math.sqrt(arr[i] * arr[i] + arr[i + 1] * arr[i + 1]))
    for i in range(6, 12, 2):
        p2 += get_point(math.sqrt(arr[i] * arr[i] + arr[i + 1] * arr[i + 1]))

    if p1 > p2:
        res = "PLAYER 1 WINS."
    elif p1 < p2:
        res = "PLAYER 2 WINS."
    else:
        res = "TIE."

    print(f"SCORE: {p1} to {p2}, {res}")
