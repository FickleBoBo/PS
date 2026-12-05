import sys

input = sys.stdin.readline

st = {"ChongChong"}

n = int(input())
for _ in range(n):
    s1, s2 = input().split()

    if s1 in st:
        st.add(s2)
    if s2 in st:
        st.add(s1)

print(len(st))
