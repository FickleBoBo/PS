import sys

input = sys.stdin.readline

n, m = map(int, input().split())
st1 = {input().rstrip() for _ in range(n)}
st2 = {input().rstrip() for _ in range(m)}
inter = sorted(st1 & st2)

print(len(inter))
print("\n".join(inter))
