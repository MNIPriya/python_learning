#this is my first python program 
print("hello world !")
print(" i like pizza ")
print("it's really good ")
#variable -> string , integer , float boolean
full_name = "Priya B V"
print(f"hello my name is {full_name}")
age = 25
print(f"you are {age}years old")
gpa = 9.1 
print(f"you gpa is {gpa}")
is_student = True
print(f"are you a student : {is_student}")
if is_student:
    print("you are a student")
else :
    print("you aren't student ")
#arithmetic operations  = + add
#                          - sub
#                          * mul
#                          / division (return float)
#                          // integer  division 
#                          % remainder
friends= 5
print (friends)
friends += 1
print (friends)
friends -= 1
print (friends)
friends *= 2
print (friends)
friends /=2
print (friends)
#type casting -> from one data type to another str().int(),float(),bool()

name = "priya "
ages = 21
gpas = 4.5
is_student = True 
print(type(name))
print(type(ages))
print(type(gpas))
print(type(is_student))
gpas = int(gpas)
print(type(gpas))  
name = bool(name)
print(name)
hello = ""
hello = bool(hello)
print(hello)
# input fuction 
a = input("enter your name ")
#if statement
if age >= 18:
    print("you are an adult")
elif age <0 :
    print("you have entered an invalid age")
else:
    print("you are a child ")
#logical operator -> or , and , not 
temp = 25
is_ranining = False
if temp>35 or temp <0 or is_ranining:
    print("it's canceled")
else:
    print("let's go out ")
#while loop\
name = input ("enter your name")
while name == "":
    name = input ("enter your name ")
print(f"hello {name}")
#for loop 
for i in range (11):
    print(i) 
hi = "BRO CODE"
for letter in hi:
    print(letter , end =" -")
    
import time
for i in range (10,0,-1):
    print(i)
    time.sleep(1)
print("happy new year!")
#list[] = mutable , move flexible 
#tuple () immutable ,faster 
#set{}= mutable ,unorder
#list 
fruits = ["apple","orange ","banana"]
for fruit in fruits:
    print(fruit)
    #fruits.append("mango")
    #fruits.remove("mango")
    #fruits.pop(0)
    #fruits.clear()
#value never changes 
friends = ("jimin ","jin","suga", "namjoon", "jhope", "jungkook","v")
#set
friends = {"jimin ","jin","suga", "namjoon", "jhope", "jungkook","v"}
print(friends)