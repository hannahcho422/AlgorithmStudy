mid, finals = map(int, input().split())
if mid >= 90 :
    if finals >= 95 :
        print(100000)
    elif finals >= 90 :
        print(50000)
    else :
        print(0)
else:
    print(0)