import math
import sys
from collections import deque

input = sys.stdin.readline

MAX = 9999


def sieve(n):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


def bfs(a, b):
    q = deque([a])

    vis = [False] * (1 + MAX)
    vis[a] = True

    dist = 0

    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == b:
                return dist

            for i in range(10):
                n1 = cur // 10 * 10 + i
                n2 = cur // 100 * 100 + i * 10 + cur % 10
                n3 = cur // 1000 * 1000 + i * 100 + cur % 100
                n4 = i * 1000 + cur % 1000

                for nxt in (n1, n2, n3, n4):
                    if nxt >= 1000 and is_prime[nxt] and not vis[nxt]:
                        q.append(nxt)
                        vis[nxt] = True

        dist += 1

    return -1


is_prime = sieve(MAX)

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())

    dist = bfs(a, b)
    if dist == -1:
        print("Impossible")
    else:
        print(dist)
