a, n = map(int, input().split())

sum = a + n

for _ in range(n):
    print(sum)
    sum += n
