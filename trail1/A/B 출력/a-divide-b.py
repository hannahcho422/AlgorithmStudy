a, b = map(int, input().split())

print(a // b, end = ".")

remainder = a % b

for i in range(20):
    remainder *= 10
    print(remainder // b, end = "")
    remainder %= b


