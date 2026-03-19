
s = 0
n = {1,2,3,4,5,6,8}

for i in range(1,100):

    s += i
    if i == 100:
        break
    elif  i == 2**2:
        print(i)


print(s)