print("hello world")
name = input("enter your name")
print(f"hello {name}")
#swap two numbers without third variable 
a = 5
b= 10
a = a+b
b = a-b
a= a-b
print(f"a is{a},b is {b}")
# check it's even or odd
for i in range(10) :
    if i%2==0 :
        print("even")
    else:
        print("odd")
#find the largest of three number 
c = 15
if a>b and a>c:
    print("a is largest")
elif b>a and b>c:
    print("b is largest")
else :
    print("c is largest")
#convert celcius to farenheit
celsius = 32 
farenheit = celsius + 32
print(f"celsius {celsius} converted to the farenheit is {farenheit} ")
# calculate simple intrest 
p = 1000
t = 5
r = 10
simple_interset = (p*t*r)/100
print(simple_interset)
#check whether positive ,negative or zero 
num = 0
if num ==0 :
    print("zero")
elif num >0:
    print("positive")
else :
    print("negative")
for i in range(101):
    print(i)
#find the sum of first n numbers 
n = int(input("enter the value of n"))
sum = 0
for i in range(n+1):
    sum = sum+ i
print(sum)
