import math
import sys

input = sys.stdin.readline


def ccw(x1, y1, x2, y2, x3, y3):
    cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    return (cross > 0) - (cross < 0)


xa, ya, xb, yb, xc, yc = map(int, input().split())

if ccw(xa, ya, xb, yb, xc, yc) == 0:
    print(-1)
else:
    a, b, c = (xa, ya), (xb, yb), (xc, yc)
    sides = sorted([math.dist(a, b), math.dist(b, c), math.dist(c, a)])
    print(2 * (sides[2] - sides[0]))
