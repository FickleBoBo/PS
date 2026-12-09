import heapq
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
pq = list(map(int, input().split()))
heapq.heapify(pq)

for _ in range(m):
    x = heapq.heappop(pq)
    y = heapq.heappop(pq)
    heapq.heappush(pq, x + y)
    heapq.heappush(pq, x + y)

print(sum(pq))
