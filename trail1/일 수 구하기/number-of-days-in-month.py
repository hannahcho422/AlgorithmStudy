n = int(input())

if n == 2:
    print(28)
elif ((1 <= n <= 7) and (n % 2 != 0)) or ((8 <= n <= 12) and (n %2 == 0)):
    print(31)
else:
    print(30)