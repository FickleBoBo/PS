import sys

input = sys.stdin.readline

row = [False] * 8
col = [False] * 8
diag1 = [False] * 16
diag2 = [False] * 16

cnt = 0
flag = True
for i in range(8):
    s = input().rstrip()

    for j in range(8):
        if s[j] == ".":
            continue

        if row[i] or col[j] or diag1[i + j] or diag2[i - j + 8]:
            flag = False
        row[i] = col[j] = diag1[i + j] = diag2[i - j + 8] = True
        cnt += 1

print("valid" if flag and cnt == 8 else "invalid")
