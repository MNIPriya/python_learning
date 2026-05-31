character_name = "priya"# these are the varable 
character_age = 21
is_Female = True
print("there once was a human named " + character_name +",")
print("she was " , character_age ," old")
print(f"she is {character_age} old")
print(f"she is a female {is_Female}")
#working with strings 
print("girafee \n is big ")
print("giraffe \"academy\"")
#concadination 
phrase = "priya"
print(phrase + " is cool")
#convert to lowercase 
print(phrase.lower())
#convert to uppercase 
print(phrase.upper())
# checking wether this is in the upper case or lower case
print(phrase.isupper())
print(phrase.islower())
#changing and checking 
print(phrase.upper().isupper())
print(len(phrase))#length of the the string 
print(phrase[1])#fetchs the letter from the string  
print(phrase.index("p"))#fetch the index of the letter 
#print(phrase.replace("p","r"))
# working with numbers 
print(3+4)
print(3-4)
print(3*4)
print(3/4)
print(3%4)
print(3*(4 +5))
num = 5
print(str(num))
print(abs(num))#this gives the absolute value of the num 
print(pow(3,2))#power fuction
print(max(3,2))#max fuction
print(min(3,2))#min fuction
print(round(3.2))#round fuction 
#to get the math function
from math import *
print(floor(3.7))
print(ceil(3.7))
print(sqrt(36))
