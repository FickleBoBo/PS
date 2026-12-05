import sys
from collections import deque

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    p = input().rstrip()
    n = int(input())
    line = input().rstrip()[1:-1]

    dq = deque(line.split(",") if n else [])
    is_rev = False
    flag = True
    for c in p:
        if c == "R":
            is_rev = not is_rev
        else:
            if not dq:
                flag = False
                break

            if is_rev:
                dq.pop()
            else:
                dq.popleft()

    if flag:
        if is_rev:
            dq.reverse()

        print(f"[{','.join(dq)}]")
    else:
        print("error")
