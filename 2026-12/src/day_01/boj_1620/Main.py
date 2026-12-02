import sys

input = sys.stdin.readline

mp = {}
n, m = map(int, input().split())

for i in range(1, n + 1):
    name = input().rstrip()
    mp[str(i)] = name
    mp[name] = str(i)

print("\n".join(mp[input().rstrip()] for _ in range(m)))
