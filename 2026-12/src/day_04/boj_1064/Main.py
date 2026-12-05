import math
import sys

input = sys.stdin.readline

xa, ya, xb, yb, xc, yc = map(int, input().split())

if (yb - ya) * (xc - xa) == (yc - ya) * (xb - xa):
    print(-1)
else:
    a, b, c = (xa, ya), (xb, yb), (xc, yc)
    sides = sorted([math.dist(a, b), math.dist(b, c), math.dist(c, a)])
    print(2 * (sides[2] - sides[0]))
