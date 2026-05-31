#x = input("enter the first number")
#y = input("enter the 2nd number")
#result = float(x) + float(y)
#print(result)
num1 = float(input("enter the first number"))
op = input("enter the operator ")
num2 = float(input("enter the second number"))
if op == "+" :
    print(num1+num2)
elif op == "-":
    print(num1 - num2)
elif op == "*": 
    print(num1*num2)
elif op == "/":
    print (num1/num2)
elif op =="%":  
    print(num1%num2)
else :
    print("operator not found")