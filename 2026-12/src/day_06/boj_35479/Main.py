import sys

input = sys.stdin.readline

r, g, b = map(int, input().split())
if r == 0 and g == 0 and b == 0:
    print("0 0 0 1")
else:
    rp = r / 255
    gp = g / 255
    bp = b / 255

    k = 1 - max(rp, gp, bp)
    c = (1 - rp - k) / (1 - k)
    m = (1 - gp - k) / (1 - k)
    y = (1 - bp - k) / (1 - k)

    print(c, m, y, k)
