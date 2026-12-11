import sys

input = sys.stdin.readline

arr = list(map(int, input().split()))

for i in range(4):
    for j in range(4 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            print(*arr)
