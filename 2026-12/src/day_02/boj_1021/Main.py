import sys
from collections import deque

input = sys.stdin.readline

n, m = map(int, input().split())
dq = deque(range(1, n + 1))

cnt = 0
for x in map(int, input().split()):
    pos = dq.index(x)

    if pos <= n // 2:
        cnt += pos
        dq.rotate(-pos)
    else:
        cnt += n - pos
        dq.rotate(n - pos)
    dq.popleft()
    n -= 1

print(cnt)
