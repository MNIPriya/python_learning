def fibonicci(num):
    a = 1
    b = 1
    for i in range(0,num+1):
        c = a+b
        a = b
        b = c
    return c 
num = int(input("enter the number"))
print(f"the fibonnici series of {num} is {fibonicci(num)}")