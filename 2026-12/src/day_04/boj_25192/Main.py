import sys

input = sys.stdin.readline

n = int(input())
st = set()
cnt = 0

for _ in range(n):
    line = input().rstrip()

    if line == "ENTER":
        cnt += len(st)
        st.clear()
    else:
        st.add(line)
cnt += len(st)

print(cnt)
