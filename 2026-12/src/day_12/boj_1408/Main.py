import sys

input = sys.stdin.readline

h1, m1, s1 = map(int, input().split(":"))
h2, m2, s2 = map(int, input().split(":"))

diff = ((h2 - h1) * 3600 + (m2 - m1) * 60 + s2 - s1) % (24 * 3600)
m, s = divmod(diff, 60)
h, m = divmod(m, 60)

print(f"{h:02}:{m:02}:{s:02}")
