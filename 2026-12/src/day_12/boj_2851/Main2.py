import sys

input = sys.stdin.readline

arr = [int(input()) for _ in range(10)]

psum = [0] * (1 + 10)
for i in range(1, 11):
    psum[i] = psum[i - 1] + arr[i - 1]

ans = 0
diff = 1000
for i in range(1, 11):
    if abs(psum[i] - 100) <= diff:
        ans = psum[i]
        diff = abs(psum[i] - 100)

print(ans)
