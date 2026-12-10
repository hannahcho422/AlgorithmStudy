a, b, c = map(int, input().split())

if a > b:
    if b > c:       # a > b > c
        print(b)
    else:           # c > b
        if a > c:   # a > c > b
            print(c)
        else:       # c > a > b
            print(a)
elif a < b:
    if a > c:       # b > a > c
        print(a)
    else:           # c > a
        if b > c:   # b > c > a
            print(c)
        else:       # c > b > a
            print(b)
        