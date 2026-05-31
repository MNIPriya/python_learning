def prime(num):
    for i in range(2,num+1):
        if i %num== 0 :
            print(f"{i} is not a prime number")
        else :
            return (f"{i} ia a prime number")
num = int(input("enter the number"))
print(prime(num))


        