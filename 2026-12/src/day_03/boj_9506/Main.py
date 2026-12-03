import sys

input = sys.stdin.readline
out = []

while True:
    n = int(input())
    if n == -1:
        break

    arr = []
    total = 0
    for i in range(1, n):
        if n % i == 0:
            arr.append(i)
            total += i

    if total == n:
        out.append(f"{n} = {' + '.join(map(str, arr))}")
    else:
        out.append(f"{n} is NOT perfect.")

print("\n".join(out))
