symp1, temp1 = input().split()   # 증상 체온
symp2, temp2 = input().split()
symp3, temp3 = input().split()

status = ''
emergency = 0

if symp1 == 'Y':
    if int(temp1) >= 37:
        status = 'A'
        emergency += 1
    else:
        status = 'C'
else:
    if int(temp1) >= 37:
        status = 'B'
    else:
        status = 'D'
if symp2 == 'Y':
    if int(temp2) >= 37 :
        status = 'A'
        emergency += 1
    else:
        status = 'C'
else:
    if int(temp2) >= 37:
        status = 'B'
    else:
        status = 'D'
if symp3 == 'Y':
    if int(temp3) >= 37 :
        status = 'A'
        emergency += 1
    else:
        status = 'C'
else:
    if int(temp3) >= 37:
        status = 'B'
    else:
        status = 'D'

if emergency >= 2:
    print('E')
else:
    print('N')