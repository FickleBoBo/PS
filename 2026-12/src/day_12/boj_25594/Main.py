import sys

input = sys.stdin.readline

words = [
    "aespa",
    "baekjoon",
    "cau",
    "debug",
    "edge",
    "firefox",
    "golang",
    "haegang",
    "iu",
    "java",
    "kotlin",
    "lol",
    "mips",
    "null",
    "os",
    "python",
    "query",
    "roka",
    "solvedac",
    "tod",
    "unix",
    "virus",
    "whale",
    "xcode",
    "yahoo",
    "zebra",
]
mp = {w[0]: w for w in words}

s = input().rstrip()
res = []
flag = True

i = 0
while i < len(s):
    code = mp[s[i]]
    if not s.startswith(code, i):
        flag = False
        break

    res.append(s[i])
    i += len(code)

if flag:
    print("It's HG!")
    print("".join(res))
else:
    print("ERROR!")
