import sys

input = sys.stdin.readline

while True:
    arr = sorted(map(int, input().split()))
    if arr[0] == 0:
        break

    if arr[0] * arr[0] + arr[1] * arr[1] == arr[2] * arr[2]:
        print("right")
    else:
        print("wrong")
