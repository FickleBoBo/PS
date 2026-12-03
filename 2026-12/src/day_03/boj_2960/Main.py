import sys

input = sys.stdin.readline


def sieve(n, k):
    is_prime = [True] * (1 + n)
    is_prime[0] = is_prime[1] = False
    cnt = 0

    for i in range(2, n + 1):
        if is_prime[i]:
            cnt += 1
            if cnt == k:
                return i

            for j in range(i * i, n + 1, i):
                if is_prime[j]:
                    is_prime[j] = False

                    cnt += 1
                    if cnt == k:
                        return j


n, k = map(int, input().split())
print(sieve(n, k))
